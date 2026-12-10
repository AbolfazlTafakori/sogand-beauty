import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { formatTomanPersian } from '../lib/auth.js';
import { requirePermission } from '../lib/rbac.js';
import {
  PaymentService,
  maskMobile,
  resolveAppBaseUrl,
  serializePaymentTx
} from '../lib/payments/payment.service.js';

const initiateSchema = z.object({
  targetType: z.enum(['ORDER', 'APPOINTMENT', 'WORKSHOP']),
  targetId: z.string().min(2),
  mobile: z.string().optional()
});

function escapeHtml(raw: string): string {
  return String(raw || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

export async function paymentsRoutes(app: FastifyInstance): Promise<void> {
  app.post('/api/v1/payments/initiate', async (request, reply) => {
    const body = initiateSchema.parse(request.body);
    const data = await PaymentService.initiatePayment({
      targetType: body.targetType,
      targetId: body.targetId,
      mobile: body.mobile,
      baseUrl: resolveAppBaseUrl(request)
    });

    return reply.status(201).send({
      ok: true,
      data: {
        trackingCode: data.trackingCode,
        authority: data.authority,
        gatewayUrl: data.gatewayUrl,
        provider: data.provider,
        amountToman: data.amountToman,
        amountRial: data.amountRial
      }
    });
  });

  app.get('/api/v1/payments/mock-gateway', async (request, reply) => {
    const { authority } = z.object({ authority: z.string().default('') }).parse(request.query);
    const tx = authority ? await prisma.paymentTransaction.findUnique({ where: { authority } }) : null;

    if (!tx) {
      return reply.status(404).type('text/html; charset=utf-8').send(`<!DOCTYPE html>
<html lang="fa" dir="rtl"><head><meta charset="utf-8" /><title>خطای درگاه شبیه‌ساز</title></head>
<body style="font-family:Tahoma,sans-serif;background:#fff8f8;color:#28161d;display:flex;align-items:center;justify-content:center;min-height:100vh;text-align:center;">
  <div style="background:#fff;border:1px solid #debec8;border-radius:20px;padding:32px;max-width:420px;">
    <h2 style="color:#ba1a1a;">تراکنش بانکی یافت نشد یا منقضی شده است</h2>
    <a href="/index.html" style="display:inline-block;margin-top:16px;padding:10px 20px;background:#b10e6b;color:#fff;border-radius:999px;text-decoration:none;">بازگشت به سایت</a>
  </div>
</body></html>`);
    }

    const okUrl = `/api/v1/payments/callback?authority=${encodeURIComponent(tx.authority)}&status=OK`;
    const cancelUrl = `/api/v1/payments/callback?authority=${encodeURIComponent(tx.authority)}&status=NOK`;

    return reply.type('text/html; charset=utf-8').send(`<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>درگاه پرداخت شبیه‌سازی‌شده شاپرک | سالن و آکادمی سوگند</title>
  <style>
    body{margin:0;min-height:100vh;background:linear-gradient(135deg,#fff8f8 0%,#ffe8ee 100%);font-family:Vazirmatn,Tahoma,sans-serif;color:#28161d;display:flex;align-items:center;justify-content:center;padding:20px}
    .card{background:#fff;border:1px solid #debec8;border-radius:28px;max-width:460px;width:100%;padding:28px;box-shadow:0 20px 50px rgba(177,14,107,.12)}
    .badge{display:inline-flex;align-items:center;gap:6px;background:#ffd9e4;color:#b10e6b;padding:6px 14px;border-radius:999px;font-size:12px;font-weight:700}
    h1{font-size:20px;margin:14px 0 6px}
    .sub{font-size:13px;color:#574048;margin:0 0 20px;line-height:1.7}
    .box{background:#fff0f3;border:1px solid #debec8;border-radius:18px;padding:16px;margin-bottom:20px;font-size:13px}
    .row{display:flex;justify-content:space-between;align-items:center;padding:6px 0;border-bottom:1px dashed #debec8}
    .row:last-child{border-bottom:0}
    .amt{font-size:20px;font-weight:800;color:#b10e6b}
    .actions{display:grid;gap:12px}
    .btn{display:flex;align-items:center;justify-content:center;height:48px;border-radius:14px;font-weight:700;font-size:14px;text-decoration:none;transition:transform .15s}
    .btn:active{transform:scale(.98)}
    .btn-ok{background:#38645c;color:#fff;box-shadow:0 8px 20px rgba(56,100,92,.25)}
    .btn-fail{background:#fff;color:#ba1a1a;border:1px solid #f2b8b5}
    .foot{text-align:center;font-size:11px;color:#574048;margin-top:16px}
  </style>
</head>
<body>
  <main class="card">
    <span class="badge">شبیه‌ساز امن شاپرک (Sandbox / Test)</span>
    <h1>درگاه پرداخت اینترنتی سالن و آکادمی سوگند</h1>
    <p class="sub">${escapeHtml(tx.description)}</p>
    <div class="box">
      <div class="row"><span>پذیرنده:</span><strong>مرکز تخصصی مو و زیبایی سوگند (گلس دریم)</strong></div>
      <div class="row"><span>کد رهگیری پرداخت:</span><strong dir="ltr">${escapeHtml(tx.trackingCode)}</strong></div>
      <div class="row"><span>موبایل پرداخت‌کننده:</span><strong dir="ltr">${escapeHtml(maskMobile(tx.payerMobile))}</strong></div>
      <div class="row"><span>مبلغ (ریال):</span><strong dir="ltr">${formatTomanPersian(Number(tx.amountRial))} ریال</strong></div>
      <div class="row"><span>مبلغ قابل پرداخت:</span><span class="amt">${formatTomanPersian(tx.amountToman)} تومان</span></div>
    </div>
    <div class="actions">
      <a id="mockPaySuccessBtn" href="${okUrl}" class="btn btn-ok">پرداخت موفق (شبیه‌سازی شاپرک)</a>
      <a id="mockPayCancelBtn" href="${cancelUrl}" class="btn btn-fail">انصراف / خطای بانکی</a>
    </div>
    <p class="foot">در محیط تولید، این صفحه به صورت خودکار به درگاه رسمی زرین‌پال یا زیبال هدایت می‌شود.</p>
  </main>
</body>
</html>`);
  });

  app.get('/api/v1/payments/callback', async (request, reply) => {
    const q = z.object({
      Authority: z.string().optional(),
      authority: z.string().optional(),
      trackId: z.string().optional(),
      Status: z.string().optional(),
      status: z.string().optional(),
      success: z.string().optional()
    }).parse(request.query);

    const resolvedAuthority = q.Authority || q.authority || q.trackId;
    const resolvedStatus = q.Status || q.status;

    const appBase = resolveAppBaseUrl(request);
    try {
      const outcome = await PaymentService.handleGatewayCallback({
        authority: resolvedAuthority,
        statusParam: resolvedStatus,
        successParam: q.success
      });

      if (outcome.outcome === 'not_found') {
        return reply.redirect(`${appBase}/payment-callback.html?status=failed&reason=not_found`);
      }
      if (outcome.outcome === 'success') {
        return reply.redirect(
          `${appBase}/payment-callback.html?tracking=${encodeURIComponent(outcome.tx.trackingCode)}&status=success`
        );
      }

      const reason = outcome.outcome === 'cancelled' ? 'cancelled' : 'verify_failed';
      return reply.redirect(
        `${appBase}/payment-callback.html?tracking=${encodeURIComponent(outcome.tx.trackingCode)}&status=failed&reason=${reason}`
      );
    } catch (err) {
      request.log.error({ err, authority: resolvedAuthority }, 'Payment callback error');
      return reply.redirect(`${appBase}/payment-callback.html?status=failed&reason=server_error`);
    }
  });

  app.get('/api/v1/payments/receipt/:trackingCode', async (request) => {
    const { trackingCode } = z.object({ trackingCode: z.string().min(3) }).parse(request.params);
    const data = await PaymentService.getReceiptByTrackingCode(trackingCode);
    return { ok: true, data };
  });

  app.get('/api/v1/admin/payments', { preHandler: [requirePermission('financial')] }, async () => {
    const [status, transactions] = await Promise.all([
      Promise.resolve(PaymentService.getGatewayStatus()),
      prisma.paymentTransaction.findMany({
        orderBy: { createdAt: 'desc' },
        take: 50
      })
    ]);

    return {
      ok: true,
      data: {
        ...status,
        verifiedCount: transactions.filter((t) => t.status === 'VERIFIED').length,
        transactions: transactions.map(serializePaymentTx)
      }
    };
  });
}
