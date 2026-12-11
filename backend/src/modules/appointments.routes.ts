import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { AppError } from '../lib/errors.js';
import { generateTrackingCode, normalizeIranianMobile, toLatinDigits } from '../lib/auth.js';
import { PaymentService, releaseExpiredPendingHolds, resolveAppBaseUrl } from '../lib/payments/payment.service.js';
import { requireCustomer, requirePermission, requireStaff } from '../lib/rbac.js';
import { SmsService } from '../lib/sms/sms.service.js';
import { withCodeRetry } from '../lib/codes.js';

const createAppointmentSchema = z.object({
  clientName: z.string().min(2),
  clientPhone: z.string().min(10),
  staffId: z.string().optional().nullable(),
  staffName: z.string().min(2),
  serviceTitle: z.string().min(2),
  serviceIds: z.array(z.string()).optional(),
  cabin: z.string().optional(),
  channel: z.enum(['ONLINE', 'PHONE', 'WALKIN', 'SOCIAL', 'VIP']).default('ONLINE'),
  dateShamsi: z.string().min(6),
  timeSlot: z.string().min(4),
  durationMinutes: z.number().int().min(15).max(480).default(120),
  totalPrice: z.number().int().min(0),
  depositAmount: z.number().int().min(0),
  depositMethod: z.string().default('ZARINPAL'),
  paymentMode: z.enum(['GATEWAY', 'DIRECT']).default('DIRECT'),
  notes: z.string().optional(),
  hairPhotoUrl: z.string().optional().nullable()
});

const adminAppointmentSchema = createAppointmentSchema.extend({
  overrideCapacity: z.boolean().default(false),
  sendSmsNotification: z.boolean().default(false)
});

const timeBlockSchema = z.object({
  staffId: z.string().optional().nullable(),
  dateShamsi: z.string().min(6),
  timeSlot: z.string().min(4),
  title: z.string().min(2),
  note: z.string().optional()
});

async function createBookedAppointment(
  data: z.infer<typeof createAppointmentSchema>,
  overrideCapacity: boolean
) {
  await releaseExpiredPendingHolds();
  const normalizedPhone = normalizeIranianMobile(data.clientPhone);
  const normDate = toLatinDigits(data.dateShamsi.trim());
  const normSlot = toLatinDigits(data.timeSlot.trim());
  const isGateway = data.paymentMode === 'GATEWAY';
  const effectiveDeposit =
    isGateway && data.depositAmount <= 0
      ? Math.max(100000, Math.round(data.totalPrice * 0.3))
      : data.depositAmount;

  return withCodeRetry(() => prisma.$transaction(async (tx) => {
    let resolvedStaffId = data.staffId || null;
    if (!resolvedStaffId && data.staffName) {
      const matchedStaff = await tx.staffAccount.findFirst({
        where: { fullName: { contains: data.staffName.trim() } },
        select: { id: true }
      });
      if (matchedStaff) resolvedStaffId = matchedStaff.id;
    }

    // Serialize concurrent bookings for the same staff + date + slot. Without this
    // a transaction-level lock, the check-then-insert below races under PostgreSQL's
    // default READ COMMITTED isolation and the same slot can be booked twice.
    const slotLockKey = `appt:${normDate}|${normSlot}|${(resolvedStaffId ?? data.staffName.trim()).toLowerCase()}`;
    await tx.$executeRaw`SELECT pg_advisory_xact_lock(hashtext(${slotLockKey}))`;

    if (!overrideCapacity) {
      const conflict = await tx.appointment.findFirst({
        where: {
          dateShamsi: normDate,
          timeSlot: normSlot,
          status: { not: 'CANCELLED' },
          OR: [
            ...(resolvedStaffId ? [{ staffId: resolvedStaffId }] : []),
            { staffName: data.staffName.trim() }
          ]
        }
      });
      if (conflict) {
        throw new AppError(
          409,
          'SLOT_CONFLICT',
          `تداخل سانس: متخصص «${data.staffName}» در تاریخ ${data.dateShamsi} ساعت ${data.timeSlot} نوبت دیگری دارد.`
        );
      }

      const block = await tx.timeBlock.findFirst({
        where: {
          dateShamsi: normDate,
          timeSlot: normSlot,
          OR: [
            { staffId: null },
            ...(resolvedStaffId ? [{ staffId: resolvedStaffId }] : [])
          ]
        }
      });
      if (block) {
        throw new AppError(
          409,
          'TIME_BLOCKED',
          `این سانس مسدود شده است: ${block.title}`
        );
      }
    }

    let user = await tx.user.findUnique({ where: { mobile: normalizedPhone } });
    if (!user) {
      const count = await tx.user.count();
      user = await tx.user.create({
        data: {
          fullName: data.clientName.trim(),
          mobile: normalizedPhone,
          crmCode: `#CRM-${1100 + count + 1}`,
          loyaltyPoints: 100
        }
      });
    }

    return tx.appointment.create({
      data: {
        trackingCode: generateTrackingCode('SOG'),
        clientId: user.id,
        clientName: data.clientName.trim(),
        clientPhone: normalizedPhone,
        staffId: resolvedStaffId,
        staffName: data.staffName.trim(),
        serviceTitle: data.serviceTitle.trim(),
        serviceIds: data.serviceIds || [],
        cabin: data.cabin || 'کابین ۱ VIP',
        channel: data.channel,
        dateShamsi: normDate,
        timeSlot: normSlot,
        durationMinutes: data.durationMinutes,
        totalPrice: data.totalPrice,
        depositAmount: effectiveDeposit,
        depositMethod: data.depositMethod,
        paymentStatus: isGateway ? 'PENDING' : effectiveDeposit > 0 ? 'DEPOSIT_PAID' : 'PENDING',
        status: isGateway ? 'WAITING' : 'CONFIRMED',
        notes: data.notes,
        hairPhotoUrl: data.hairPhotoUrl || null
      }
    });
  }));
}

export async function appointmentsRoutes(app: FastifyInstance): Promise<void> {
  app.get('/api/v1/appointments/availability', async (request) => {
    await releaseExpiredPendingHolds();
    const q = z.object({
      date: z.string().min(4),
      staffId: z.string().optional()
    }).parse(request.query);

    const normDate = toLatinDigits(q.date.trim());
    const [appointments, blocks] = await Promise.all([
      prisma.appointment.findMany({
        where: {
          dateShamsi: normDate,
          status: { not: 'CANCELLED' },
          ...(q.staffId ? { staffId: q.staffId } : {})
        },
        select: { id: true, timeSlot: true, staffId: true, staffName: true, durationMinutes: true }
      }),
      prisma.timeBlock.findMany({
        where: {
          dateShamsi: normDate,
          ...(q.staffId ? { OR: [{ staffId: q.staffId }, { staffId: null }] } : {})
        }
      })
    ]);

    return { ok: true, data: { dateShamsi: normDate, bookedSlots: appointments, blocks } };
  });

  app.post('/api/v1/appointments', async (request, reply) => {
    const body = createAppointmentSchema.parse(request.body);
    const created = await createBookedAppointment(body, false);
    if (body.paymentMode === 'GATEWAY') {
      const payment = await PaymentService.initiatePayment({
        targetType: 'APPOINTMENT',
        targetId: created.id,
        mobile: created.clientPhone,
        baseUrl: resolveAppBaseUrl(request)
      });
      return reply.status(201).send({
        ok: true,
        data: {
          ...created,
          appointment: created,
          payment,
          gatewayUrl: payment.gatewayUrl,
          trackingCode: payment.trackingCode
        }
      });
    }
    return reply.status(201).send({ ok: true, data: created });
  });

  app.get('/api/v1/appointments/mine', { preHandler: [requireCustomer] }, async (request) => {
    const appointments = await prisma.appointment.findMany({
      where: {
        OR: [
          { clientId: request.user.sub },
          { clientPhone: request.user.mobile }
        ]
      },
      orderBy: { createdAt: 'desc' }
    });
    return { ok: true, data: appointments };
  });

  app.patch('/api/v1/appointments/:id/cancel', { preHandler: [requireCustomer] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const existing = await prisma.appointment.findUnique({ where: { id } });
    if (!existing) throw new AppError(404, 'APPOINTMENT_NOT_FOUND', 'نوبت مورد نظر یافت نشد.');

    if (request.user.kind !== 'staff' && existing.clientId !== request.user.sub && existing.clientPhone !== request.user.mobile) {
      throw new AppError(403, 'FORBIDDEN', 'شما مجاز به لغو این نوبت نیستید.');
    }

    const updated = await prisma.appointment.update({
      where: { id },
      data: {
        status: 'CANCELLED',
        ...(existing.paymentStatus === 'DEPOSIT_PAID' ? { paymentStatus: 'REFUNDED' } : {})
      }
    });
    void SmsService.sendBookingCancelled(updated.clientPhone, { trackingCode: updated.trackingCode });
    return { ok: true, data: updated };
  });

  app.get('/api/v1/appointments', { preHandler: [requirePermission('calendar')] }, async (request) => {
    const q = z.object({
      date: z.string().optional(),
      status: z.string().optional(),
      staffId: z.string().optional()
    }).parse(request.query);

    const where: Record<string, unknown> = {};
    if (q.date) where.dateShamsi = toLatinDigits(q.date.trim());
    if (q.status && q.status !== 'all') where.status = q.status;
    if (q.staffId) where.staffId = q.staffId;

    const list = await prisma.appointment.findMany({
      where,
      orderBy: [{ dateShamsi: 'desc' }, { timeSlot: 'asc' }]
    });
    return { ok: true, data: list };
  });

  app.post('/api/v1/appointments/admin', { preHandler: [requirePermission('calendar')] }, async (request, reply) => {
    const body = adminAppointmentSchema.parse(request.body);
    const created = await createBookedAppointment(body, body.overrideCapacity);

    await prisma.securityAuditLog.create({
      data: {
        actorId: request.user.sub,
        actorName: request.user.fullName,
        action: `ثبت نوبت اپراتوری (${created.trackingCode}) برای ${created.clientName}${body.overrideCapacity ? ' با مجوز افزایش ظرفیت' : ''}`,
        target: `APPOINTMENT:${created.id}`,
        ipAddress: request.ip
      }
    });

    if (body.sendSmsNotification) {
      void SmsService.sendBookingConfirmed(created.clientPhone, {
        trackingCode: created.trackingCode,
        dateShamsi: created.dateShamsi,
        timeSlot: created.timeSlot,
        staffName: created.staffName
      });
    }

    return reply.status(201).send({ ok: true, data: created });
  });

  app.patch('/api/v1/appointments/:id', { preHandler: [requirePermission('calendar')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = z.object({
      dateShamsi: z.string().optional(),
      timeSlot: z.string().optional(),
      staffName: z.string().optional(),
      cabin: z.string().optional(),
      status: z.enum(['CONFIRMED', 'WAITING', 'IN_PROGRESS', 'COMPLETED', 'CANCELLED']).optional(),
      paymentStatus: z.enum(['PENDING', 'DEPOSIT_PAID', 'PAID', 'REFUNDED']).optional(),
      notes: z.string().optional()
    }).parse(request.body);

    const updated = await prisma.appointment.update({
      where: { id },
      data: {
        ...body,
        ...(body.dateShamsi ? { dateShamsi: toLatinDigits(body.dateShamsi) } : {}),
        ...(body.timeSlot ? { timeSlot: toLatinDigits(body.timeSlot) } : {})
      }
    });
    return { ok: true, data: updated };
  });

  app.delete('/api/v1/appointments/:id', { preHandler: [requirePermission('calendar')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    await prisma.appointment.delete({ where: { id } });
    return { ok: true, data: { deleted: true, id } };
  });

  app.get('/api/v1/calendar/blocks', { preHandler: [requirePermission('calendar')] }, async (request) => {
    const { date } = z.object({ date: z.string().optional() }).parse(request.query);
    const blocks = await prisma.timeBlock.findMany({
      where: date ? { dateShamsi: toLatinDigits(date) } : undefined,
      orderBy: { createdAt: 'desc' }
    });
    return { ok: true, data: blocks };
  });

  app.post('/api/v1/calendar/blocks', { preHandler: [requirePermission('calendar')] }, async (request, reply) => {
    const body = timeBlockSchema.parse(request.body);
    const created = await prisma.timeBlock.create({
      data: {
        staffId: body.staffId || null,
        dateShamsi: toLatinDigits(body.dateShamsi),
        timeSlot: toLatinDigits(body.timeSlot),
        title: body.title,
        note: body.note
      }
    });

    return reply.status(201).send({ ok: true, data: created });
  });

  app.delete('/api/v1/calendar/blocks/:id', { preHandler: [requirePermission('calendar')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    await prisma.timeBlock.delete({ where: { id } });
    return { ok: true, data: { deleted: true, id } };
  });

  app.post('/api/v1/appointments/:id/photos', { preHandler: [requireStaff] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = z.object({
      beforePhotoUrl: z.string().min(1),
      afterPhotoUrl: z.string().min(1),
      formulaNotes: z.string().optional()
    }).parse(request.body);

    const updated = await prisma.appointment.update({
      where: { id },
      data: {
        beforePhotoUrl: body.beforePhotoUrl,
        afterPhotoUrl: body.afterPhotoUrl,
        formulaNotes: body.formulaNotes
      }
    });
    return { ok: true, data: updated };
  });
}
