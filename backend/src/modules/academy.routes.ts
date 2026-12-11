import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { AppError } from '../lib/errors.js';
import { generateTrackingCode, normalizeIranianMobile, toPersianDigits } from '../lib/auth.js';
import { PaymentService, releaseExpiredPendingHolds, resolveAppBaseUrl } from '../lib/payments/payment.service.js';
import { requirePermission } from '../lib/rbac.js';

const workshopBookingSchema = z.object({
  courseId: z.string().optional().nullable(),
  sessionKey: z.string().default('default'),
  seatCode: z.string().min(2).max(10),
  studentName: z.string().min(2),
  studentPhone: z.string().min(10),
  nationalId: z.string().min(8),
  latinName: z.string().optional(),
  paymentType: z.enum(['FULL', 'DEPOSIT']).default('FULL'),
  paymentMode: z.enum(['GATEWAY', 'DIRECT']).default('DIRECT')
});

const examSubmitSchema = z.object({
  studentNameFa: z.string().min(2),
  studentNameEn: z.string().min(2),
  courseTitle: z.string().default('مسترکلاس تخصصی احیا و تریکولوژی مو (Gloss Dream)'),
  answers: z.array(z.string()).min(1)
});

// Official server-side answer key for 20-question final CPD assessment (index-based fallback default)
const OFFICIAL_EXAM_KEY = [
  'b', 'a', 'c', 'b', 'd', 'a', 'c', 'b', 'a', 'd',
  'b', 'c', 'a', 'd', 'b', 'c', 'a', 'b', 'c', 'd'
];

export async function academyRoutes(app: FastifyInstance): Promise<void> {
  app.get('/api/v1/academy/courses', async (request) => {
    const { category } = z.object({ category: z.string().optional() }).parse(request.query);
    const courses = await prisma.course.findMany({
      where: category && category !== 'all' ? { category: category as any } : undefined,
      orderBy: { createdAt: 'asc' }
    });
    return { ok: true, data: courses };
  });

  app.patch('/api/v1/academy/courses/:id', { preHandler: [requirePermission('cms')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = z.object({
      title: z.string().min(3).optional(),
      instructor: z.string().min(2).optional(),
      price: z.number().int().min(0).optional(),
      capacityRemaining: z.number().int().min(0).optional(),
      status: z.enum(['OPEN', 'ALMOST_FULL', 'FULL', 'ACTIVE_LMS']).optional()
    }).parse(request.body);

    const updated = await prisma.course.update({ where: { id }, data: body });
    return { ok: true, data: updated };
  });

  app.get('/api/v1/academy/workshops/seats', async (request) => {
    await releaseExpiredPendingHolds();
    const { sessionKey } = z.object({ sessionKey: z.string().default('default') }).parse(request.query);
    const bookings = await prisma.workshopBooking.findMany({
      where: { sessionKey },
      select: { seatCode: true, status: true, studentName: true }
    });
    return {
      ok: true,
      data: {
        sessionKey,
        bookedSeats: bookings.map((b) => b.seatCode),
        bookings
      }
    };
  });

  app.post('/api/v1/academy/workshops/bookings', async (request, reply) => {
    await releaseExpiredPendingHolds();
    const body = workshopBookingSchema.parse(request.body);
    const phone = normalizeIranianMobile(body.studentPhone);
    const seatNorm = body.seatCode.trim().toUpperCase();
    const isGateway = body.paymentMode === 'GATEWAY';

    const booking = await prisma.$transaction(async (tx) => {
      const existing = await tx.workshopBooking.findUnique({
        where: { sessionKey_seatCode: { sessionKey: body.sessionKey, seatCode: seatNorm } }
      });
      if (existing) {
        throw new AppError(
          409,
          'SEAT_ALREADY_BOOKED',
          `صندلی شماره ${seatNorm} پیش‌تر رزرو شده است؛ لطفاً صندلی دیگری را انتخاب کنید.`
        );
      }

      const isVipRow = seatNorm.startsWith('A');
      const basePrice = isVipRow ? 4800000 : 3200000;
      const totalPrice = body.paymentType === 'FULL' ? Math.round(basePrice * 0.9) : basePrice;
      const paidAmount = body.paymentType === 'FULL' ? totalPrice : 1000000;

      if (body.courseId) {
        const courseExists = await tx.course.findUnique({
          where: { id: body.courseId },
          select: { id: true, capacityRemaining: true }
        });
        if (!courseExists) {
          throw new AppError(404, 'COURSE_NOT_FOUND', 'دوره یا کارگاه انتخاب‌شده یافت نشد.');
        }
        // Enforce capacity only when it is tracked (null = unlimited). The guarded
        // decrement previously no-oped silently on a full course and still created
        // the booking, letting capacity be exceeded.
        if (!isGateway && courseExists.capacityRemaining !== null) {
          const cap = await tx.course.updateMany({
            where: { id: body.courseId, capacityRemaining: { gt: 0 } },
            data: { capacityRemaining: { decrement: 1 } }
          });
          if (cap.count === 0) {
            throw new AppError(409, 'COURSE_FULL', 'ظرفیت این کارگاه تکمیل شده است؛ امکان ثبت‌نام نیست.');
          }
        }
      }

      return tx.workshopBooking.create({
        data: {
          trackingCode: generateTrackingCode('WKS'),
          courseId: body.courseId || null,
          sessionKey: body.sessionKey,
          seatCode: seatNorm,
          studentName: body.studentName.trim(),
          studentPhone: phone,
          nationalId: body.nationalId.trim(),
          latinName: body.latinName?.trim(),
          paymentType: body.paymentType,
          totalPrice,
          paidAmount,
          status: isGateway ? 'RESERVED' : 'PAID'
        }
      });
    });

    if (isGateway) {
      const payment = await PaymentService.initiatePayment({
        targetType: 'WORKSHOP',
        targetId: booking.id,
        mobile: phone,
        baseUrl: resolveAppBaseUrl(request)
      });
      return reply.status(201).send({
        ok: true,
        data: {
          ...booking,
          booking,
          payment,
          gatewayUrl: payment.gatewayUrl,
          trackingCode: payment.trackingCode
        }
      });
    }

    return reply.status(201).send({ ok: true, data: booking });
  });

  app.get('/api/v1/academy/notes', async (request) => {
    const { lessonId } = z.object({ lessonId: z.coerce.number().int().optional() }).parse(request.query);
    const notes = await prisma.academyNote.findMany({
      where: lessonId ? { lessonId } : undefined,
      orderBy: { createdAt: 'desc' }
    });
    return { ok: true, data: notes };
  });

  app.post('/api/v1/academy/notes', async (request, reply) => {
    const body = z.object({
      lessonId: z.number().int().min(1),
      timestampLabel: z.string().min(1),
      content: z.string().min(2)
    }).parse(request.body);
    const created = await prisma.academyNote.create({ data: body });
    return reply.status(201).send({ ok: true, data: created });
  });

  app.get('/api/v1/academy/questions', async (request) => {
    const { lessonId } = z.object({ lessonId: z.coerce.number().int().optional() }).parse(request.query);
    const questions = await prisma.academyQuestion.findMany({
      where: lessonId ? { lessonId } : undefined,
      orderBy: { createdAt: 'desc' }
    });
    return { ok: true, data: questions };
  });

  app.post('/api/v1/academy/questions', async (request, reply) => {
    const body = z.object({
      lessonId: z.number().int().min(1),
      studentName: z.string().default('هنرجوی آکادمی'),
      questionText: z.string().min(3)
    }).parse(request.body);
    const created = await prisma.academyQuestion.create({ data: body });
    return reply.status(201).send({ ok: true, data: created });
  });

  app.post('/api/v1/academy/assignments', async (request, reply) => {
    const body = z.object({
      lessonId: z.number().int().min(1),
      beforeImageUrl: z.string().optional().nullable(),
      afterImageUrl: z.string().optional().nullable(),
      formulaUsed: z.string().min(2),
      tempAndPasses: z.string().min(2)
    }).parse(request.body);

    const created = await prisma.academyAssignment.create({ data: body });
    return reply.status(201).send({ ok: true, data: created });
  });

  app.post('/api/v1/academy/exams/submit', async (request) => {
    const body = examSubmitSchema.parse(request.body);
    const totalQuestions = Math.max(OFFICIAL_EXAM_KEY.length, body.answers.length);
    let correct = 0;
    body.answers.forEach((ans, i) => {
      const expected = OFFICIAL_EXAM_KEY[i] || 'b';
      if (String(ans).trim().toLowerCase() === expected) {
        correct++;
      }
    });

    const scorePercent = Math.round((correct / totalQuestions) * 100);
    const passed = scorePercent >= 70;
    let certificate = null;

    if (passed) {
      const serial = generateTrackingCode('QAL-UK');
      certificate = await prisma.academyCertificate.create({
        data: {
          serial,
          studentNameFa: body.studentNameFa.trim(),
          studentNameEn: body.studentNameEn.trim(),
          courseTitle: body.courseTitle,
          score: `${toPersianDigits(scorePercent)} از ۱۰۰`
        }
      });
    }

    return {
      ok: true,
      data: {
        scorePercent,
        passed,
        correctAnswers: correct,
        totalQuestions,
        certificate
      }
    };
  });

  app.post('/api/v1/academy/certificates', { preHandler: [requirePermission('reception')] }, async (request, reply) => {
    const body = z.object({
      studentNameFa: z.string().min(2),
      studentNameEn: z.string().min(2),
      courseTitle: z.string().min(3),
      score: z.string().min(1)
    }).parse(request.body);

    const serial = generateTrackingCode('QAL-UK');
    const created = await prisma.academyCertificate.create({
      data: {
        serial,
        studentNameFa: body.studentNameFa.trim(),
        studentNameEn: body.studentNameEn.trim(),
        courseTitle: body.courseTitle.trim(),
        score: body.score.trim()
      }
    });

    return reply.status(201).send({ ok: true, data: created });
  });

  app.get('/api/v1/academy/certificates/:serial', async (request) => {
    const { serial } = z.object({ serial: z.string() }).parse(request.params);
    const cert = await prisma.academyCertificate.findFirst({
      where: { serial: { equals: serial.trim(), mode: 'insensitive' } }
    });
    if (!cert) {
      throw new AppError(404, 'CERTIFICATE_NOT_FOUND', 'مدرکی با این شماره سریال در سامانه QAL یافت نشد.');
    }
    return { ok: true, data: cert };
  });
}
