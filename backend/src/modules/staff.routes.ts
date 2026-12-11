import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { AppError } from '../lib/errors.js';
import { hashSecret, normalizeIranianMobile, toLatinDigits } from '../lib/auth.js';
import { computeArtistNetCommission, computeCommissionSummary } from '../lib/finance.js';
import { csvRow } from '../lib/csv.js';
import { requirePermission, requireStaff } from '../lib/rbac.js';

const createStaffSchema = z.object({
  fullName: z.string().min(2),
  mobile: z.string().min(10),
  username: z.string().min(3),
  password: z.string().min(6),
  role: z.enum(['OWNER', 'BRANCH_MANAGER', 'RECEPTION', 'CASHIER', 'ACADEMY_ADMIN', 'STYLIST']).default('RECEPTION'),
  roleTitle: z.string().optional(),
  specialtyLine: z.string().optional(),
  commissionRate: z.number().int().min(0).max(100).default(0),
  iban: z.string().optional(),
  permissions: z.record(z.boolean()).default({ calendar: true, pos: false, crm: true })
});

const patchStaffSchema = z.object({
  fullName: z.string().min(2).optional(),
  mobile: z.string().min(10).optional(),
  role: z.enum(['OWNER', 'BRANCH_MANAGER', 'RECEPTION', 'CASHIER', 'ACADEMY_ADMIN', 'STYLIST']).optional(),
  roleTitle: z.string().optional(),
  isActive: z.boolean().optional(),
  permissions: z.record(z.boolean()).optional()
});

const shiftUpdateSchema = z.object({
  staffId: z.string(),
  days: z.array(z.enum(['SAT', 'SUN', 'MON', 'TUE', 'WED', 'THU'])).min(1),
  shiftLabel: z.string().min(1),
  pattern: z.string().default('10-18'),
  startTime: z.string().optional(),
  endTime: z.string().optional()
});

const leaveSchema = z.object({
  staffId: z.string(),
  dayOfWeek: z.enum(['SAT', 'SUN', 'MON', 'TUE', 'WED', 'THU']),
  leaveType: z.enum(['daily-off', 'hourly-leave', 'workshop-block']),
  shiftLabel: z.string().min(1),
  leaveReason: z.string().optional(),
  blockOnlineBooking: z.boolean().default(true)
});

export async function staffRoutes(app: FastifyInstance): Promise<void> {
  app.get('/api/v1/staff/accounts', { preHandler: [requirePermission('roles')] }, async () => {
    const accounts = await prisma.staffAccount.findMany({
      select: {
        id: true,
        staffCode: true,
        username: true,
        fullName: true,
        mobile: true,
        role: true,
        roleTitle: true,
        specialtyLine: true,
        commissionRate: true,
        iban: true,
        permissions: true,
        isProtected: true,
        isActive: true,
        createdAt: true
      },
      orderBy: { createdAt: 'asc' }
    });
    return { ok: true, data: accounts };
  });

  app.post('/api/v1/staff/accounts', { preHandler: [requirePermission('roles')] }, async (request, reply) => {
    const body = createStaffSchema.parse(request.body);
    // Privilege-escalation guard: only an OWNER may mint an OWNER-role account.
    if (body.role === 'OWNER' && request.user.role !== 'OWNER') {
      throw new AppError(403, 'OWNER_ROLE_FORBIDDEN', 'فقط مالک سالن می‌تواند حساب با نقش «مالک» ایجاد کند.');
    }
    const mobile = normalizeIranianMobile(body.mobile);
    const count = await prisma.staffAccount.count();
    const staffCode = `STF-${101 + count + 1}`;

    const roleTitleMap: Record<string, string> = {
      OWNER: 'مالک سالن',
      BRANCH_MANAGER: 'مدیر داخلی سالن',
      RECEPTION: 'سرپرست پذیرش / منشی',
      CASHIER: 'مسئول صندوق و مالی',
      ACADEMY_ADMIN: 'ادمین آکادمی و انبار',
      STYLIST: 'مستر تخصصی سالن'
    };

    const created = await prisma.staffAccount.create({
      data: {
        staffCode,
        username: body.username.trim(),
        passwordHash: hashSecret(body.password),
        fullName: body.fullName.trim(),
        mobile,
        role: body.role,
        roleTitle: body.roleTitle || roleTitleMap[body.role],
        specialtyLine: body.specialtyLine,
        commissionRate: body.commissionRate,
        iban: body.iban,
        permissions: body.permissions,
        isProtected: false,
        isActive: true
      },
      select: {
        id: true,
        staffCode: true,
        username: true,
        fullName: true,
        mobile: true,
        role: true,
        roleTitle: true,
        permissions: true,
        isProtected: true,
        isActive: true
      }
    });

    await prisma.securityAuditLog.create({
      data: {
        actorId: request.user.sub,
        actorName: request.user.fullName,
        action: `ایجاد حساب پرسنلی جدید برای «${created.fullName}» (${created.staffCode})`,
        target: `STAFF:${created.id}`,
        ipAddress: request.ip
      }
    });

    return reply.status(201).send({ ok: true, data: created });
  });

  app.patch('/api/v1/staff/accounts/:id', { preHandler: [requirePermission('roles')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = patchStaffSchema.parse(request.body);
    // Privilege-escalation guard: only an OWNER may elevate an account to OWNER.
    if (body.role === 'OWNER' && request.user.role !== 'OWNER') {
      throw new AppError(403, 'OWNER_ROLE_FORBIDDEN', 'فقط مالک سالن می‌تواند نقش «مالک» را اعطا کند.');
    }

    const existing = await prisma.staffAccount.findFirst({
      where: { OR: [{ id }, { staffCode: id }, { username: id }] }
    });
    if (!existing) throw new AppError(404, 'STAFF_NOT_FOUND', 'حساب پرسنلی یافت نشد.');

    if (existing.isProtected) {
      if (body.isActive === false || (body.role && body.role !== 'OWNER')) {
        throw new AppError(
          403,
          'PROTECTED_SUPER_ADMIN',
          'حساب مالک سالن (Super Admin) محافظت‌شده است و امکان غیرفعالسازی یا کاهش نقش آن وجود ندارد.'
        );
      }
    }

    const updated = await prisma.staffAccount.update({
      where: { id: existing.id },
      data: {
        ...(body.fullName ? { fullName: body.fullName.trim() } : {}),
        ...(body.mobile ? { mobile: normalizeIranianMobile(body.mobile) } : {}),
        ...(body.role && !existing.isProtected ? { role: body.role } : {}),
        ...(body.roleTitle ? { roleTitle: body.roleTitle } : {}),
        ...(body.isActive !== undefined && !existing.isProtected ? { isActive: body.isActive } : {}),
        ...(body.permissions ? { permissions: body.permissions } : {})
      },
      select: {
        id: true,
        staffCode: true,
        username: true,
        fullName: true,
        mobile: true,
        role: true,
        roleTitle: true,
        permissions: true,
        isProtected: true,
        isActive: true
      }
    });

    await prisma.securityAuditLog.create({
      data: {
        actorId: request.user.sub,
        actorName: request.user.fullName,
        action: `به‌روزرسانی اطلاعات یا وضعیت دسترسی «${updated.fullName}»`,
        target: `STAFF:${updated.id}`,
        ipAddress: request.ip
      }
    });

    return { ok: true, data: updated };
  });

  app.get('/api/v1/staff/audit-logs', { preHandler: [requirePermission('roles')] }, async () => {
    const logs = await prisma.securityAuditLog.findMany({ orderBy: { createdAt: 'desc' }, take: 30 });
    return { ok: true, data: logs };
  });

  app.get('/api/v1/staff/shifts', { preHandler: [requireStaff] }, async () => {
    const staffWithShifts = await prisma.staffAccount.findMany({
      where: { shifts: { some: {} } },
      select: {
        id: true,
        staffCode: true,
        fullName: true,
        roleTitle: true,
        shifts: { orderBy: { dayOfWeek: 'asc' } }
      },
      orderBy: { createdAt: 'asc' }
    });
    return { ok: true, data: staffWithShifts };
  });

  app.put('/api/v1/staff/shifts', { preHandler: [requirePermission('calendar')] }, async (request) => {
    const body = shiftUpdateSchema.parse(request.body);
    const staffExists = await prisma.staffAccount.findUnique({ where: { id: body.staffId }, select: { id: true } });
    if (!staffExists) throw new AppError(404, 'STAFF_NOT_FOUND', 'حساب پرسنلی یافت نشد.');
    const results = [];
    for (const day of body.days) {
      const rec = await prisma.staffShift.upsert({
        where: { staffId_dayOfWeek: { staffId: body.staffId, dayOfWeek: day } },
        update: {
          shiftLabel: body.shiftLabel,
          pattern: body.pattern,
          startTime: body.startTime,
          endTime: body.endTime,
          isLeave: body.pattern === 'off',
          blockOnlineBooking: body.pattern === 'off'
        },
        create: {
          staffId: body.staffId,
          dayOfWeek: day,
          shiftLabel: body.shiftLabel,
          pattern: body.pattern,
          startTime: body.startTime,
          endTime: body.endTime,
          isLeave: body.pattern === 'off',
          blockOnlineBooking: body.pattern === 'off'
        }
      });
      results.push(rec);
    }
    return { ok: true, data: results };
  });

  app.post('/api/v1/staff/shifts/leave', { preHandler: [requirePermission('calendar')] }, async (request) => {
    const body = leaveSchema.parse(request.body);
    const staffExists = await prisma.staffAccount.findUnique({ where: { id: body.staffId }, select: { id: true } });
    if (!staffExists) throw new AppError(404, 'STAFF_NOT_FOUND', 'حساب پرسنلی یافت نشد.');
    const updated = await prisma.staffShift.upsert({
      where: { staffId_dayOfWeek: { staffId: body.staffId, dayOfWeek: body.dayOfWeek } },
      update: {
        shiftLabel: body.shiftLabel,
        pattern: body.leaveType,
        isLeave: true,
        leaveType: body.leaveType,
        leaveReason: body.leaveReason,
        blockOnlineBooking: body.blockOnlineBooking
      },
      create: {
        staffId: body.staffId,
        dayOfWeek: body.dayOfWeek,
        shiftLabel: body.shiftLabel,
        pattern: body.leaveType,
        isLeave: true,
        leaveType: body.leaveType,
        leaveReason: body.leaveReason,
        blockOnlineBooking: body.blockOnlineBooking
      }
    });
    return { ok: true, data: updated };
  });

  app.get('/api/v1/staff/commissions', { preHandler: [requirePermission('financial')] }, async () => {
    const rows = await prisma.commissionRecord.findMany({
      include: {
        staff: {
          select: { id: true, fullName: true, specialtyLine: true, iban: true, nationalId: true }
        }
      },
      orderBy: { createdAt: 'asc' }
    });

    const enriched = rows.map((r) => ({
      ...r,
      computedNet: computeArtistNetCommission(r)
    }));
    const summary = computeCommissionSummary(rows);

    return { ok: true, data: { records: enriched, summary } };
  });

  app.post('/api/v1/staff/commissions/settle', { preHandler: [requirePermission('financial')] }, async (request) => {
    const body = z.object({
      gateway: z.string().default('saman'),
      pin: z.string().min(4)
    }).parse(request.body);

    const expectedPin = process.env.PAYA_SETTLE_PIN || '1234';
    if (toLatinDigits(body.pin.trim()) !== expectedPin) {
      throw new AppError(403, 'INVALID_PIN', 'رمز امنیتی تسویه پایا نادرست است.');
    }

    const updatedCount = await prisma.$transaction(async (tx) => {
      const res = await tx.commissionRecord.updateMany({
        where: { status: 'PENDING' },
        data: { status: 'PAID', settledAt: new Date(), gateway: body.gateway }
      });

      await tx.securityAuditLog.create({
        data: {
          actorId: request.user.sub,
          actorName: request.user.fullName,
          action: `تایید و دستور انتقال پایا گروهی پورسانت (${res.count} آرتیست)`,
          target: 'COMMISSION_SETTLEMENT',
          ipAddress: request.ip
        }
      });

      return res.count;
    });

    const rows = await prisma.commissionRecord.findMany({ include: { staff: true }, orderBy: { createdAt: 'asc' } });
    return {
      ok: true,
      data: {
        settledCount: updatedCount,
        records: rows,
        summary: computeCommissionSummary(rows)
      }
    };
  });

  app.get('/api/v1/staff/commissions/paya.csv', { preHandler: [requirePermission('financial')] }, async (_request, reply) => {
    const rows = await prisma.commissionRecord.findMany({
      include: { staff: true },
      orderBy: { createdAt: 'asc' }
    });

    const headers = ['نام آرتیست', 'شماره شبا (IBAN)', 'مبلغ خالص (تومان)', 'بابت شرح خدمات', 'کد ملی', 'وضعیت'];
    const csvLines = [csvRow(headers)];
    for (const r of rows) {
      const net = computeArtistNetCommission(r);
      csvLines.push(csvRow([
        r.staff.fullName,
        r.staff.iban || '-',
        String(net),
        `تسویه پورسانت ${r.staff.specialtyLine || r.periodLabel}`,
        r.staff.nationalId || '-',
        r.status
      ]));
    }

    reply.header('Content-Type', 'text/csv; charset=utf-8');
    reply.header('Content-Disposition', 'attachment; filename="paya_settlement.csv"');
    return reply.send('\uFEFF' + csvLines.join('\r\n'));
  });
}
