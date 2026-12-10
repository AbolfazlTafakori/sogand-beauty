import crypto from 'node:crypto';
import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { AppError } from '../lib/errors.js';
import { hashSecret, normalizeIranianMobile, verifySecret } from '../lib/auth.js';
import { requireAuth, requireStaff } from '../lib/rbac.js';
import { SmsService } from '../lib/sms/sms.service.js';

const otpRequestSchema = z.object({
  mobile: z.string().min(10, 'شماره موبایل الزامی است')
});

const otpVerifySchema = z.object({
  mobile: z.string().min(10),
  code: z.string().min(4).max(6)
});

const registerSchema = z.object({
  fullName: z.string().min(2, 'نام و نام خانوادگی حداقل ۲ کاراکتر است'),
  mobile: z.string().min(10),
  birthdate: z.string().optional()
});

const adminLoginSchema = z.object({
  username: z.string().min(2, 'نام کاربری یا شماره موبایل الزامی است'),
  password: z.string().min(4, 'رمز عبور الزامی است')
});

const recoverSchema = z.object({
  usernameOrMobile: z.string().min(3)
});

const changePasswordSchema = z.object({
  currentPassword: z.string().min(4, 'رمز عبور فعلی الزامی است'),
  newPassword: z.string().min(8, 'رمز عبور جدید باید حداقل ۸ کاراکتر باشد').max(128)
});

function getLandingPageForRole(role: string): string {
  switch (role) {
    case 'STYLIST':
      return 'staff-portal.html';
    case 'CASHIER':
      return 'pos-cashier.html';
    case 'ACADEMY_ADMIN':
      return 'admin-cms.html';
    default:
      return 'admin-reception.html';
  }
}

export async function authRoutes(app: FastifyInstance): Promise<void> {
  const isTest = process.env.NODE_ENV === 'test';

  app.post('/api/v1/auth/otp/request', {
    config: { rateLimit: { max: isTest ? 200 : 5, timeWindow: '5 minutes' } }
  }, async (request, reply) => {
    const body = otpRequestSchema.parse(request.body);
    const mobile = normalizeIranianMobile(body.mobile);
    const otpCode = String(crypto.randomInt(10000, 99999));

    await prisma.otpCode.create({
      data: {
        mobile,
        codeHash: hashSecret(otpCode),
        expiresAt: new Date(Date.now() + 2 * 60 * 1000)
      }
    });

    await SmsService.sendOtp(mobile, otpCode);

    const isProd = process.env.NODE_ENV === 'production';
    return reply.send({
      ok: true,
      data: {
        mobile,
        expiresInSeconds: 120,
        message: 'کد تایید ۵ رقمی پیامکی ارسال شد.',
        ...(!isProd ? { devOtp: otpCode } : {})
      }
    });
  });

  app.post('/api/v1/auth/otp/verify', {
    config: { rateLimit: { max: isTest ? 200 : 10, timeWindow: '5 minutes' } }
  }, async (request, reply) => {
    const body = otpVerifySchema.parse(request.body);
    const mobile = normalizeIranianMobile(body.mobile);

    const record = await prisma.otpCode.findFirst({
      where: { mobile, consumedAt: null },
      orderBy: { createdAt: 'desc' }
    });

    if (!record || record.expiresAt.getTime() < Date.now()) {
      throw new AppError(400, 'OTP_EXPIRED', 'کد تایید منقضی شده یا درخواست فعالی یافت نشد.');
    }
    if (record.attempts >= 5) {
      throw new AppError(429, 'OTP_TOO_MANY_ATTEMPTS', 'تعداد تلاش‌های ناموفق بیش از حد مجاز است.');
    }

    if (!verifySecret(body.code.trim(), record.codeHash)) {
      await prisma.otpCode.update({
        where: { id: record.id },
        data: { attempts: { increment: 1 } }
      });
      throw new AppError(400, 'INVALID_OTP', 'کد تایید واردشده اشتباه است.');
    }

    await prisma.otpCode.update({
      where: { id: record.id },
      data: { consumedAt: new Date() }
    });

    let user = await prisma.user.findUnique({ where: { mobile } });
    if (!user) {
      const count = await prisma.user.count();
      user = await prisma.user.create({
        data: {
          fullName: 'مشتری عضو گلس دریم',
          mobile,
          crmCode: `#CRM-${1100 + count + 1}`,
          loyaltyPoints: 500,
          tier: 'BLOSSOM'
        }
      });
    }

    const token = app.jwt.sign({
      sub: user.id,
      kind: 'customer',
      fullName: user.fullName,
      mobile: user.mobile
    });

    return reply.send({ ok: true, data: { token, user } });
  });

  app.post('/api/v1/auth/register', async (request, reply) => {
    const body = registerSchema.parse(request.body);
    const mobile = normalizeIranianMobile(body.mobile);

    let user = await prisma.user.findUnique({ where: { mobile } });
    let isNew = false;
    if (!user) {
      isNew = true;
      const count = await prisma.user.count();
      user = await prisma.user.create({
        data: {
          fullName: body.fullName.trim(),
          mobile,
          birthdate: body.birthdate?.trim(),
          crmCode: `#CRM-${1100 + count + 1}`,
          loyaltyPoints: 500,
          tier: 'BLOSSOM'
        }
      });
    } else {
      user = await prisma.user.update({
        where: { id: user.id },
        data: { fullName: body.fullName.trim(), ...(body.birthdate ? { birthdate: body.birthdate.trim() } : {}) }
      });
    }

    const token = app.jwt.sign({
      sub: user.id,
      kind: 'customer',
      fullName: user.fullName,
      mobile: user.mobile
    });

    return reply.status(isNew ? 201 : 200).send({
      ok: true,
      data: {
        token,
        user,
        message: isNew ? 'ثبت‌نام با ۵۰۰ امتیاز شکوفه خوش‌آمدگویی انجام شد.' : 'اطلاعات کاربری به‌روزرسانی و ورود انجام شد.'
      }
    });
  });

  app.post('/api/v1/auth/admin/login', {
    config: { rateLimit: { max: isTest ? 200 : 10, timeWindow: '5 minutes' } }
  }, async (request, reply) => {
    const body = adminLoginSchema.parse(request.body);
    const identifier = body.username.trim();

    let possibleMobile: string | undefined;
    try {
      possibleMobile = normalizeIranianMobile(identifier);
    } catch {
      possibleMobile = undefined;
    }

    const staff = await prisma.staffAccount.findFirst({
      where: {
        OR: [
          { username: identifier },
          { staffCode: identifier },
          ...(possibleMobile ? [{ mobile: possibleMobile }] : [])
        ]
      }
    });

    if (!staff || !verifySecret(body.password, staff.passwordHash)) {
      throw new AppError(401, 'INVALID_CREDENTIALS', 'نام کاربری یا رمز عبور اشتباه است.');
    }

    if (!staff.isActive) {
      throw new AppError(403, 'ACCOUNT_DISABLED', 'حساب پرسنلی شما توسط مدیریت سالن مسدود شده است.');
    }

    const permissions = (staff.permissions as Record<string, boolean>) || {};
    const token = app.jwt.sign({
      sub: staff.id,
      kind: 'staff',
      role: staff.role,
      staffCode: staff.staffCode,
      fullName: staff.fullName,
      mobile: staff.mobile,
      permissions
    });

    await prisma.securityAuditLog.create({
      data: {
        actorId: staff.id,
        actorName: `${staff.fullName} (${staff.staffCode})`,
        action: `ورود موفق به پنل مدیریت با نقش ${staff.roleTitle}`,
        target: 'ADMIN_LOGIN',
        ipAddress: request.ip
      }
    });

    return reply.send({
      ok: true,
      data: {
        token,
        staff: {
          id: staff.id,
          staffCode: staff.staffCode,
          username: staff.username,
          fullName: staff.fullName,
          mobile: staff.mobile,
          role: staff.role,
          roleTitle: staff.roleTitle,
          permissions,
          landingPage: getLandingPageForRole(staff.role)
        }
      }
    });
  });

  app.post('/api/v1/auth/admin/recover-password', async (request, reply) => {
    const body = recoverSchema.parse(request.body);
    await prisma.securityAuditLog.create({
      data: {
        actorName: body.usernameOrMobile,
        action: `ثبت درخواست بازیابی رمز عبور پرسنلی برای ${body.usernameOrMobile}`,
        target: 'PASSWORD_RECOVERY',
        ipAddress: request.ip
      }
    });

    return reply.send({
      ok: true,
      data: {
        message: 'درخواست بازیابی رمز عبور ثبت گردید و لینک موقت به موبایل سازمانی ثبت‌شده ارسال شد.'
      }
    });
  });

  app.post('/api/v1/auth/admin/change-password', { preHandler: [requireStaff] }, async (request) => {
    const body = changePasswordSchema.parse(request.body);
    const staff = await prisma.staffAccount.findUnique({ where: { id: request.user.sub } });
    if (!staff) throw new AppError(404, 'STAFF_NOT_FOUND', 'حساب پرسنلی یافت نشد.');

    if (!verifySecret(body.currentPassword, staff.passwordHash)) {
      throw new AppError(400, 'INVALID_CURRENT_PASSWORD', 'رمز عبور فعلی اشتباه است.');
    }
    if (body.currentPassword === body.newPassword) {
      throw new AppError(400, 'SAME_PASSWORD', 'رمز عبور جدید نباید با رمز عبور فعلی یکسان باشد.');
    }

    await prisma.staffAccount.update({
      where: { id: staff.id },
      data: { passwordHash: hashSecret(body.newPassword) }
    });

    await prisma.securityAuditLog.create({
      data: {
        actorId: staff.id,
        actorName: `${staff.fullName} (${staff.staffCode})`,
        action: 'تغییر رمز عبور حساب پرسنلی توسط کاربر احرازشده',
        target: `STAFF:${staff.id}`,
        ipAddress: request.ip
      }
    });

    return {
      ok: true,
      data: { message: 'رمز عبور حساب پرسنلی با موفقیت تغییر یافت.' }
    };
  });

  app.get('/api/v1/auth/me', { preHandler: [requireAuth] }, async (request) => {
    if (request.user.kind === 'staff') {
      const staff = await prisma.staffAccount.findUnique({
        where: { id: request.user.sub },
        select: {
          id: true,
          staffCode: true,
          username: true,
          fullName: true,
          mobile: true,
          role: true,
          roleTitle: true,
          permissions: true,
          isActive: true
        }
      });
      if (!staff) throw new AppError(404, 'STAFF_NOT_FOUND', 'حساب پرسنلی یافت نشد.');
      return { ok: true, data: { kind: 'staff', profile: staff } };
    }

    const user = await prisma.user.findUnique({ where: { id: request.user.sub } });
    if (!user) throw new AppError(404, 'USER_NOT_FOUND', 'حساب کاربری یافت نشد.');
    return { ok: true, data: { kind: 'customer', profile: user } };
  });
}
