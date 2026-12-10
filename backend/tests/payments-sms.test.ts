import { after, before, describe, it } from 'node:test';
import assert from 'node:assert/strict';
import type { FastifyInstance } from 'fastify';
import { buildApp } from '../src/app.js';
import { prisma } from '../src/lib/prisma.js';
import { KavenegarSmsAdapter } from '../src/lib/sms/providers/kavenegar.js';
import { SmsIrAdapter } from '../src/lib/sms/providers/smsir.js';
import { ZarinPalAdapter } from '../src/lib/payments/providers/zarinpal.js';
import { ZibalAdapter } from '../src/lib/payments/providers/zibal.js';

let app: FastifyInstance;
let ownerToken = '';

describe('Iranian SMS Panel & Payment Gateway Adapters + E2E Suite', () => {
  before(async () => {
    process.env.NODE_ENV = 'test';
    process.env.SMS_PROVIDER = 'console';
    process.env.PAYMENT_PROVIDER = 'mock';
    app = await buildApp();
    await app.ready();

    const loginRes = await app.inject({
      method: 'POST',
      url: '/api/v1/auth/admin/login',
      payload: { username: 'director.sogand', password: 'Sogand@1403' }
    });
    assert.equal(loginRes.statusCode, 200);
    ownerToken = loginRes.json().data.token;
  });

  after(async () => {
    await app.close();
    await prisma.$disconnect();
  });

  it('Adapters format exact Kavenegar, SMS.ir, ZarinPal v4, and Zibal v1 payloads cleanly', async () => {
    const prevEnv = { ...process.env };
    try {
      // 1. Kavenegar Verify Lookup
      process.env.KAVENEGAR_API_KEY = 'KAVE-TEST-KEY';
      process.env.SMS_TEMPLATE_OTP = 'sogand-otp';
      let capturedUrl = '';
      let capturedBody = '';
      const kave = new KavenegarSmsAdapter(async (url, init) => {
        capturedUrl = String(url);
        capturedBody = String(init?.body || '');
        return new Response(
          JSON.stringify({ return: { status: 200, message: 'تایید شد' }, entries: [{ messageid: 987654 }] }),
          { status: 200 }
        );
      });
      const kaveRes = await kave.sendTemplate({
        recipient: '09123456789',
        templateKey: 'OTP',
        tokens: ['54321'],
        maskedPreview: '*****'
      });
      assert.equal(kaveRes.ok, true);
      assert.equal(kaveRes.status, 'SENT');
      assert.equal(kaveRes.providerMessageId, '987654');
      assert.ok(capturedUrl.includes('/KAVE-TEST-KEY/verify/lookup.json'));
      assert.ok(capturedBody.includes('receptor=09123456789'));
      assert.ok(capturedBody.includes('template=sogand-otp'));
      assert.ok(capturedBody.includes('token=54321'));

      // 2. SMS.ir Verify API
      process.env.SMSIR_API_KEY = 'SMSIR-TEST-KEY';
      process.env.SMSIR_TEMPLATE_OTP = '100452';
      let smsirHeaders: Record<string, string> = {};
      let smsirPayload: Record<string, unknown> = {};
      const smsir = new SmsIrAdapter(async (_url, init) => {
        smsirHeaders = (init?.headers as Record<string, string>) || {};
        smsirPayload = JSON.parse(String(init?.body || '{}'));
        return new Response(JSON.stringify({ status: 1, message: 'موفق', data: { messageId: 112233 } }), { status: 200 });
      });
      const smsirRes = await smsir.sendTemplate({
        recipient: '09123456789',
        templateKey: 'OTP',
        tokens: ['54321'],
        parameters: [{ name: 'CODE', value: '54321' }],
        maskedPreview: '*****'
      });
      assert.equal(smsirRes.ok, true);
      assert.equal(smsirRes.providerMessageId, '112233');
      assert.equal(smsirHeaders['x-api-key'], 'SMSIR-TEST-KEY');
      assert.equal(smsirPayload.templateId, 100452);

      // 3. ZarinPal REST API v4 (Sandbox request + verify code 100 & 101)
      process.env.ZARINPAL_SANDBOX = 'true';
      process.env.ZARINPAL_MERCHANT_ID = '11111111-1111-1111-1111-111111111111';
      let zpReqUrl = '';
      let zpReqJson: Record<string, unknown> = {};
      const zp = new ZarinPalAdapter(async (url, init) => {
        zpReqUrl = String(url);
        zpReqJson = JSON.parse(String(init?.body || '{}'));
        if (zpReqUrl.endsWith('/request.json')) {
          return new Response(JSON.stringify({ data: { code: 100, authority: 'A00000000000000000000000000000012345' } }), { status: 200 });
        }
        return new Response(JSON.stringify({ data: { code: 101, ref_id: 77889900, card_pan: '6219-86**-****-1111' } }), { status: 200 });
      });
      const zpReq = await zp.requestPayment({
        amountRial: 13800000,
        callbackUrl: 'https://sogand-salon.ir/api/v1/payments/callback',
        description: 'تست زرین‌پال',
        mobile: '09123456789'
      });
      assert.equal(zpReq.ok, true);
      assert.ok(zpReqUrl.startsWith('https://sandbox.zarinpal.com/pg/v4/payment/request.json'));
      assert.equal(zpReqJson.currency, 'IRR');
      assert.equal(zpReqJson.amount, 13800000);
      assert.ok(zpReq.gatewayUrl?.startsWith('https://sandbox.zarinpal.com/pg/StartPay/A000'));
      const zpVerify = await zp.verifyPayment({ authority: zpReq.authority!, amountRial: 13800000 });
      assert.equal(zpVerify.verified, true);
      assert.equal(zpVerify.refId, '77889900');

      // 4. Zibal Gateway API v1
      process.env.ZIBAL_MERCHANT = 'zibal';
      const zb = new ZibalAdapter(async (url) => {
        if (String(url).endsWith('/v1/request')) {
          return new Response(JSON.stringify({ trackId: 39281726, result: 100, message: 'success' }), { status: 200 });
        }
        return new Response(JSON.stringify({ result: 100, refNumber: 44556677, cardNumber: '6037-99**-****-2222' }), { status: 200 });
      });
      const zbReq = await zb.requestPayment({
        amountRial: 5000000,
        callbackUrl: 'https://sogand-salon.ir/api/v1/payments/callback',
        description: 'تست زیبال'
      });
      assert.equal(zbReq.ok, true);
      assert.equal(zbReq.authority, '39281726');
      assert.equal(zbReq.gatewayUrl, 'https://gateway.zibal.ir/start/39281726');
      const zbVer = await zb.verifyPayment({ authority: '39281726', amountRial: 5000000 });
      assert.equal(zbVer.verified, true);
      assert.equal(zbVer.refId, '44556677');
    } finally {
      process.env = prevEnv;
    }
  });

  it('Masks OTP codes in SmsLog and supports admin test SMS dispatch without exposing secrets', async () => {
    const mobile = '09127770011';
    let createdOtpLogIds: string[] = [];
    try {
      const otpRes = await app.inject({
        method: 'POST',
        url: '/api/v1/auth/otp/request',
        payload: { mobile }
      });
      assert.equal(otpRes.statusCode, 200);
      const rawOtp = otpRes.json().data.devOtp as string;
      assert.match(rawOtp, /^\d{5}$/);

      const otpLogs = await prisma.smsLog.findMany({
        where: { recipient: mobile, templateKey: 'OTP' },
        orderBy: { createdAt: 'desc' },
        take: 1
      });
      assert.equal(otpLogs.length, 1);
      createdOtpLogIds.push(otpLogs[0].id);
      assert.equal(otpLogs[0].maskedPreview.includes(rawOtp), false, 'Raw OTP must NEVER be saved in SmsLog');
      assert.ok(otpLogs[0].maskedPreview.includes('*****'));

      // Admin test SMS
      const testRes = await app.inject({
        method: 'POST',
        url: '/api/v1/admin/sms/test',
        headers: { authorization: `Bearer ${ownerToken}` },
        payload: { mobile }
      });
      assert.equal(testRes.statusCode, 200);
      createdOtpLogIds.push(testRes.json().data.log.id);

      const statusRes = await app.inject({
        method: 'GET',
        url: '/api/v1/admin/sms/status',
        headers: { authorization: `Bearer ${ownerToken}` }
      });
      assert.equal(statusRes.statusCode, 200);
      assert.equal(statusRes.json().data.provider, 'CONSOLE');
      assert.equal('apiKey' in statusRes.json().data, false);
    } finally {
      if (createdOtpLogIds.length) {
        await prisma.smsLog.deleteMany({ where: { id: { in: createdOtpLogIds } } }).catch(() => {});
      }
      await prisma.otpCode.deleteMany({ where: { mobile } }).catch(() => {});
    }
  });

  it('Executes full GATEWAY Order Checkout -> Mock Shaparak -> Idempotent Callback -> Receipt Lookup', async () => {
    const testPhone = '09128881122';
    const beforeProd = await prisma.product.findUniqueOrThrow({ where: { sku: 'OLX-N3-100' } });
    const beforePromo = await prisma.promoCode.findUnique({ where: { code: 'GLOSS-GIRL' } });
    let createdOrderId = '';
    let createdPaymentId = '';
    let smsLogIds: string[] = [];

    try {
      const coRes = await app.inject({
        method: 'POST',
        url: '/api/v1/orders/checkout',
        payload: {
          customerName: 'مشتری تست درگاه',
          customerPhone: testPhone,
          shippingAddress: 'تهران، فرشته، خیابان مریم، پلاک ۱۰',
          paymentMethod: 'ONLINE',
          paymentMode: 'GATEWAY',
          promoCode: 'GLOSS-GIRL',
          usePoints: false,
          items: [{ sku: 'OLX-N3-100', itemType: 'PRODUCT', quantity: 1 }]
        }
      });
      assert.equal(coRes.statusCode, 201);
      const coData = coRes.json().data;
      createdOrderId = coData.order.id;
      createdPaymentId = coData.payment.id;

      // Before verification: order must stay PENDING and stock must NOT be decremented
      assert.equal(coData.order.paymentStatus, 'PENDING');
      assert.equal(coData.payment.amountRial, coData.payment.amountToman * 10);
      assert.ok(coData.gatewayUrl.includes('/api/v1/payments/mock-gateway?authority='));
      const midProd = await prisma.product.findUniqueOrThrow({ where: { sku: 'OLX-N3-100' } });
      assert.equal(midProd.stockQty, beforeProd.stockQty);

      // Mock bank HTML simulator renders cleanly
      const gwHtmlRes = await app.inject({
        method: 'GET',
        url: `/api/v1/payments/mock-gateway?authority=${encodeURIComponent(coData.payment.authority)}`
      });
      assert.equal(gwHtmlRes.statusCode, 200);
      assert.ok(gwHtmlRes.body.includes('پرداخت موفق'));

      // First Callback (Verify & Finalize)
      const cb1 = await app.inject({
        method: 'GET',
        url: `/api/v1/payments/callback?authority=${encodeURIComponent(coData.payment.authority)}&status=OK`
      });
      assert.equal(cb1.statusCode, 302);
      assert.ok(cb1.headers.location?.includes(`tracking=${coData.payment.trackingCode}`));
      assert.ok(cb1.headers.location?.includes('status=success'));

      const afterOrder = await prisma.order.findUniqueOrThrow({ where: { id: createdOrderId } });
      assert.equal(afterOrder.paymentStatus, 'PAID');
      assert.ok(afterOrder.rrn);

      const afterProd = await prisma.product.findUniqueOrThrow({ where: { sku: 'OLX-N3-100' } });
      assert.equal(afterProd.stockQty, beforeProd.stockQty - 1);

      const paidSmsAfterFirst = await prisma.smsLog.findMany({
        where: { recipient: testPhone, templateKey: 'ORDER_PAID' }
      });
      assert.equal(paidSmsAfterFirst.length, 1);
      smsLogIds = paidSmsAfterFirst.map((s) => s.id);

      // IDEMPOTENCY TEST: Duplicate callback MUST NOT decrement stock again or resend SMS
      const cb2 = await app.inject({
        method: 'GET',
        url: `/api/v1/payments/callback?authority=${encodeURIComponent(coData.payment.authority)}&status=OK`
      });
      assert.equal(cb2.statusCode, 302);
      assert.ok(cb2.headers.location?.includes('status=success'));

      const afterProdDup = await prisma.product.findUniqueOrThrow({ where: { sku: 'OLX-N3-100' } });
      assert.equal(afterProdDup.stockQty, beforeProd.stockQty - 1, 'Stock decremented ONLY once');

      const paidSmsAfterDup = await prisma.smsLog.findMany({
        where: { recipient: testPhone, templateKey: 'ORDER_PAID' }
      });
      assert.equal(paidSmsAfterDup.length, 1, 'ORDER_PAID SMS sent ONLY once');

      // Receipt lookup returns masked mobile & verified values
      const rcRes = await app.inject({
        method: 'GET',
        url: `/api/v1/payments/receipt/${encodeURIComponent(coData.payment.trackingCode)}`
      });
      assert.equal(rcRes.statusCode, 200);
      const rc = rcRes.json().data;
      assert.equal(rc.status, 'VERIFIED');
      assert.equal(rc.targetType, 'ORDER');
      assert.equal(rc.maskedMobile, '0912***1122');
      assert.equal(rc.balanceRemaining, 0);
    } finally {
      if (smsLogIds.length) {
        await prisma.smsLog.deleteMany({ where: { id: { in: smsLogIds } } }).catch(() => {});
      }
      if (createdPaymentId) {
        await prisma.paymentTransaction.delete({ where: { id: createdPaymentId } }).catch(() => {});
      }
      if (createdOrderId) {
        await prisma.order.delete({ where: { id: createdOrderId } }).catch(() => {});
      }
      await prisma.product.update({
        where: { id: beforeProd.id },
        data: { stockQty: beforeProd.stockQty }
      });
      if (beforePromo) {
        await prisma.promoCode.update({
          where: { id: beforePromo.id },
          data: { usedCount: beforePromo.usedCount }
        });
      }
      await prisma.user.deleteMany({ where: { mobile: testPhone } }).catch(() => {});
    }
  });

  it('Handles Appointment & Workshop gateway payments and user cancellation (status=NOK -> CANCELLED)', async () => {
    const phoneApt = '09128882233';
    const phoneWks = '09128883344';
    const phoneCancel = '09128884455';
    let aptId = '';
    let cancelAptId = '';
    let wksId = '';
    const txIds: string[] = [];

    try {
      // 1. Appointment deposit verified flow
      const aptRes = await app.inject({
        method: 'POST',
        url: '/api/v1/appointments',
        payload: {
          clientName: 'مشتری نوبت درگاه',
          clientPhone: phoneApt,
          staffName: 'نگار رادفر',
          serviceTitle: 'کراتین نانوپروتئینه',
          dateShamsi: '1403/04/15',
          timeSlot: '11:00',
          totalPrice: 2400000,
          depositAmount: 500000,
          paymentMode: 'GATEWAY'
        }
      });
      assert.equal(aptRes.statusCode, 201);
      const aptData = aptRes.json().data;
      aptId = aptData.appointment.id;
      txIds.push(aptData.payment.id);
      assert.equal(aptData.appointment.paymentStatus, 'PENDING');
      assert.equal(aptData.payment.amountToman, 500000);
      assert.equal(aptData.payment.amountRial, 5000000);

      const cbApt = await app.inject({
        method: 'GET',
        url: `/api/v1/payments/callback?authority=${encodeURIComponent(aptData.payment.authority)}&status=OK`
      });
      assert.equal(cbApt.statusCode, 302);
      assert.ok(cbApt.headers.location?.includes('status=success'));

      const confirmedApt = await prisma.appointment.findUniqueOrThrow({ where: { id: aptId } });
      assert.equal(confirmedApt.paymentStatus, 'DEPOSIT_PAID');
      assert.equal(confirmedApt.status, 'CONFIRMED');

      // 2. Workshop seat gateway booking flow
      const wksRes = await app.inject({
        method: 'POST',
        url: '/api/v1/academy/workshops/bookings',
        payload: {
          sessionKey: 'default',
          seatCode: 'D8',
          studentName: 'هنرجوی تست درگاه',
          studentPhone: phoneWks,
          nationalId: '0099887766',
          paymentType: 'DEPOSIT',
          paymentMode: 'GATEWAY'
        }
      });
      assert.equal(wksRes.statusCode, 201);
      const wksData = wksRes.json().data;
      wksId = wksData.booking.id;
      txIds.push(wksData.payment.id);
      assert.equal(wksData.booking.status, 'RESERVED');

      const cbWks = await app.inject({
        method: 'GET',
        url: `/api/v1/payments/callback?authority=${encodeURIComponent(wksData.payment.authority)}&status=OK`
      });
      assert.equal(cbWks.statusCode, 302);
      const paidWks = await prisma.workshopBooking.findUniqueOrThrow({ where: { id: wksId } });
      assert.equal(paidWks.status, 'PAID');

      // 3. Cancellation at bank marks transaction CANCELLED and leaves appointment unpaid
      const cancelRes = await app.inject({
        method: 'POST',
        url: '/api/v1/appointments',
        payload: {
          clientName: 'مشتری انصراف درگاه',
          clientPhone: phoneCancel,
          staffName: 'مهسا تهرانی',
          serviceTitle: 'بوتاکس مو',
          dateShamsi: '1403/04/16',
          timeSlot: '15:00',
          totalPrice: 1850000,
          depositAmount: 400000,
          paymentMode: 'GATEWAY'
        }
      });
      assert.equal(cancelRes.statusCode, 201);
      const cancelData = cancelRes.json().data;
      cancelAptId = cancelData.appointment.id;
      txIds.push(cancelData.payment.id);

      const cbCancel = await app.inject({
        method: 'GET',
        url: `/api/v1/payments/callback?authority=${encodeURIComponent(cancelData.payment.authority)}&status=NOK`
      });
      assert.equal(cbCancel.statusCode, 302);
      assert.ok(cbCancel.headers.location?.includes('status=failed'));
      assert.ok(cbCancel.headers.location?.includes('reason=cancelled'));

      const cancelledTx = await prisma.paymentTransaction.findUniqueOrThrow({ where: { id: cancelData.payment.id } });
      assert.equal(cancelledTx.status, 'CANCELLED');
      const unpaidApt = await prisma.appointment.findUniqueOrThrow({ where: { id: cancelAptId } });
      assert.equal(unpaidApt.paymentStatus, 'PENDING');
    } finally {
      await prisma.smsLog.deleteMany({
        where: { recipient: { in: [phoneApt, phoneWks, phoneCancel] } }
      }).catch(() => {});
      if (txIds.length) {
        await prisma.paymentTransaction.deleteMany({ where: { id: { in: txIds } } }).catch(() => {});
      }
      if (wksId) await prisma.workshopBooking.delete({ where: { id: wksId } }).catch(() => {});
      if (aptId) await prisma.appointment.delete({ where: { id: aptId } }).catch(() => {});
      if (cancelAptId) await prisma.appointment.delete({ where: { id: cancelAptId } }).catch(() => {});
      await prisma.user.deleteMany({ where: { mobile: { in: [phoneApt, phoneCancel] } } }).catch(() => {});
    }
  });
});
