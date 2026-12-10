import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { normalizeIranianMobile } from '../lib/auth.js';
import { requirePermission } from '../lib/rbac.js';
import { SmsService } from '../lib/sms/sms.service.js';

const testSmsSchema = z.object({
  mobile: z.string().min(10, 'شماره موبایل الزامی است')
});

export async function smsRoutes(app: FastifyInstance): Promise<void> {
  app.get('/api/v1/admin/sms/status', { preHandler: [requirePermission('cms')] }, async () => {
    const [snapshot, recentLogs] = await Promise.all([
      Promise.resolve(SmsService.getStatusSnapshot()),
      prisma.smsLog.findMany({
        orderBy: { createdAt: 'desc' },
        take: 50
      })
    ]);

    return {
      ok: true,
      data: {
        ...snapshot,
        recentLogs
      }
    };
  });

  app.post('/api/v1/admin/sms/test', { preHandler: [requirePermission('cms')] }, async (request, reply) => {
    const body = testSmsSchema.parse(request.body);
    const mobile = normalizeIranianMobile(body.mobile);
    const { result, log } = await SmsService.sendTestSms(mobile);

    await prisma.securityAuditLog.create({
      data: {
        actorId: request.user.sub,
        actorName: request.user.fullName,
        action: `ارسال پیامک تست به ${mobile} (${result.status})`,
        target: `SMS_TEST:${log.id}`,
        ipAddress: request.ip
      }
    });

    if (!result.ok) {
      return reply.status(502).send({
        ok: false,
        error: {
          code: 'SMS_TEST_FAILED',
          message: result.errorMessage || 'ارسال پیامک تست با خطا مواجه شد.',
          details: { log }
        }
      });
    }

    return reply.send({
      ok: true,
      data: {
        result,
        log,
        message:
          result.status === 'SIMULATED'
            ? 'پیامک تست در حالت شبیه‌ساز (Console) با موفقیت ثبت شد.'
            : 'پیامک تست با موفقیت به اپراتور پیامکی ارسال شد.'
      }
    });
  });
}
