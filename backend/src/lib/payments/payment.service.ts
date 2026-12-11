import crypto from 'node:crypto';
import type { FastifyBaseLogger, FastifyRequest } from 'fastify';
import { Prisma } from '@prisma/client';
import { prisma } from '../prisma.js';
import { AppError } from '../errors.js';
import { generateTrackingCode, normalizeIranianMobile } from '../auth.js';
import { SmsService } from '../sms/sms.service.js';
import { MockPaymentAdapter } from './providers/mock.js';
import { ZarinPalAdapter } from './providers/zarinpal.js';
import { ZibalAdapter } from './providers/zibal.js';
import type { PaymentProviderAdapter, PaymentProviderName } from './types.js';

export function resolvePaymentProviderName(): PaymentProviderName {
  const raw = (process.env.PAYMENT_PROVIDER || 'mock').trim().toLowerCase();
  if (raw === 'zarinpal') return 'ZARINPAL';
  if (raw === 'zibal') return 'ZIBAL';
  return 'MOCK';
}

export function createPaymentAdapter(
  name: PaymentProviderName = resolvePaymentProviderName()
): PaymentProviderAdapter {
  switch (name) {
    case 'ZARINPAL':
      return new ZarinPalAdapter();
    case 'ZIBAL':
      return new ZibalAdapter();
    default:
      return new MockPaymentAdapter();
  }
}

export function validatePaymentStartupConfig(logger?: FastifyBaseLogger): void {
  const name = resolvePaymentProviderName();
  const adapter = createPaymentAdapter(name);
  const cfg = adapter.isConfigured();

  if (process.env.NODE_ENV === 'production' && name !== 'MOCK' && !cfg.configured) {
    const msg = `Payment provider ${name} is active in production but missing env vars: ${cfg.missing.join(', ')}`;
    if (logger) logger.warn({ paymentMissingEnv: cfg.missing, provider: name }, msg);
    else console.warn(msg);
  }
}

export function resolveAppBaseUrl(request?: FastifyRequest): string {
  const envUrl = (process.env.APP_BASE_URL || '').trim().replace(/\/$/, '');
  if (envUrl) return envUrl;
  if (request) {
    const host = request.headers.host || '127.0.0.1:4000';
    const proto =
      String(request.headers['x-forwarded-proto'] || '').split(',')[0].trim() || request.protocol || 'http';
    return `${proto}://${host}`;
  }
  return 'http://127.0.0.1:4000';
}

export function maskMobile(mobile?: string | null): string {
  const m = String(mobile || '').trim();
  if (m.length < 8) return m || '***********';
  return `${m.slice(0, 4)}***${m.slice(-4)}`;
}

export function serializePaymentTx<T extends { amountRial: bigint | number }>(tx: T) {
  return {
    ...tx,
    amountRial: Number(tx.amountRial)
  };
}

export async function releaseExpiredPendingHolds(): Promise<number> {
  const now = new Date();
  const expiredTxs = await prisma.paymentTransaction.findMany({
    where: {
      status: 'INITIATED',
      expiresAt: { lt: now }
    },
    select: { id: true, targetType: true, targetId: true }
  });

  if (expiredTxs.length === 0) return 0;

  await prisma.$transaction(async (tx) => {
    await tx.paymentTransaction.updateMany({
      where: { id: { in: expiredTxs.map((e) => e.id) }, status: 'INITIATED' },
      data: { status: 'EXPIRED', gatewayMessage: 'مهلت ۱۵ دقیقه‌ای پرداخت منقضی شد' }
    });

    const aptIds = expiredTxs.filter((e) => e.targetType === 'APPOINTMENT').map((e) => e.targetId);
    if (aptIds.length > 0) {
      await tx.appointment.updateMany({
        where: {
          id: { in: aptIds },
          paymentStatus: 'PENDING',
          status: { in: ['WAITING', 'CONFIRMED'] }
        },
        data: { status: 'CANCELLED', notes: 'لغو خودکار به دلیل عدم تکمیل پرداخت بیعانه در مهلت ۱۵ دقیقه' }
      });
    }

    const wksIds = expiredTxs.filter((e) => e.targetType === 'WORKSHOP').map((e) => e.targetId);
    if (wksIds.length > 0) {
      await tx.workshopBooking.deleteMany({
        where: { id: { in: wksIds }, status: 'RESERVED' }
      });
    }
  });

  return expiredTxs.length;
}

export async function finalizeOrderPaymentInTx(
  txClient: Prisma.TransactionClient,
  orderId: string,
  rrn?: string | null
) {
  const order = await txClient.order.findUnique({
    where: { id: orderId },
    include: { items: true }
  });
  if (!order) {
    throw new AppError(404, 'ORDER_NOT_FOUND', 'سفارش مرتبط با این تراکنش یافت نشد.');
  }

  for (const item of order.items) {
    if (item.itemType === 'PRODUCT' && item.productId) {
      const dec = await txClient.product.updateMany({
        where: { id: item.productId, stockQty: { gte: item.quantity } },
        data: { stockQty: { decrement: item.quantity } }
      });
      if (dec.count === 0) {
        throw new AppError(409, 'INSUFFICIENT_STOCK', `موجودی محصول «${item.title}» کافی نیست.`);
      }
    }
  }

  if (order.promoCode) {
    const promo = await txClient.promoCode.findUnique({ where: { code: order.promoCode } });
    if (promo) {
      await txClient.promoCode.updateMany({
        where: {
          id: promo.id,
          OR: [{ maxUses: null }, { usedCount: { lt: promo.maxUses ?? 999999999 } }]
        },
        data: { usedCount: { increment: 1 } }
      });
    }
  }

  if (order.userId) {
    if (order.pointsRedeemed > 0) {
      await txClient.user.updateMany({
        where: { id: order.userId, loyaltyPoints: { gte: order.pointsRedeemed } },
        data: { loyaltyPoints: { decrement: order.pointsRedeemed } }
      });
    }
    const earned = order.totalAmount >= 100000 ? Math.floor(order.totalAmount / 100000) * 10 : 0;
    if (earned > 0) {
      await txClient.user.update({
        where: { id: order.userId },
        data: { loyaltyPoints: { increment: earned } }
      });
    }
  }

  return txClient.order.update({
    where: { id: order.id },
    data: {
      paymentStatus: 'PAID',
      rrn: rrn || order.rrn
    },
    include: { items: true }
  });
}

class PaymentServiceImpl {
  public getGatewayStatus() {
    const providerName = resolvePaymentProviderName();
    const adapter = createPaymentAdapter(providerName);
    const cfg = adapter.isConfigured();
    return {
      provider: adapter.name,
      sandbox: adapter.isSandbox,
      configured: cfg.configured,
      missingEnvVars: cfg.missing
    };
  }

  public async initiatePayment(input: {
    targetType: 'ORDER' | 'APPOINTMENT' | 'WORKSHOP';
    targetId: string;
    mobile?: string;
    baseUrl: string;
  }) {
    await releaseExpiredPendingHolds();

    let amountToman = 0;
    let targetCode = '';
    let payerMobile = input.mobile ? normalizeIranianMobile(input.mobile) : '';
    let description = '';

    if (input.targetType === 'ORDER') {
      const order = await prisma.order.findUnique({
        where: { id: input.targetId },
        include: { items: true }
      });
      if (!order) throw new AppError(404, 'ORDER_NOT_FOUND', 'سفارش مورد نظر یافت نشد.');
      if (order.paymentStatus === 'PAID') {
        throw new AppError(409, 'ALREADY_PAID', 'این سفارش پیش‌تر پرداخت و تایید شده است.');
      }
      for (const item of order.items) {
        if (item.itemType === 'PRODUCT' && item.productId) {
          const prod = await prisma.product.findUnique({ where: { id: item.productId } });
          if (!prod || prod.stockQty < item.quantity) {
            throw new AppError(409, 'INSUFFICIENT_STOCK', `موجودی محصول «${item.title}» کافی نیست.`);
          }
        }
      }
      amountToman = order.totalAmount;
      targetCode = order.orderCode;
      payerMobile = payerMobile || order.customerPhone;
      description = `پرداخت سفارش فروشگاه سالن سوگند (${order.orderCode})`;
    } else if (input.targetType === 'APPOINTMENT') {
      const apt = await prisma.appointment.findUnique({ where: { id: input.targetId } });
      if (!apt) throw new AppError(404, 'APPOINTMENT_NOT_FOUND', 'نوبت مورد نظر یافت نشد.');
      if (apt.status === 'CANCELLED') {
        throw new AppError(409, 'APPOINTMENT_CANCELLED', 'این نوبت لغو شده و قابل پرداخت نیست.');
      }
      if (apt.paymentStatus === 'DEPOSIT_PAID' || apt.paymentStatus === 'PAID') {
        throw new AppError(409, 'ALREADY_PAID', 'بیعانه این نوبت پیش‌تر پرداخت شده است.');
      }
      amountToman = apt.depositAmount > 0 ? apt.depositAmount : Math.round(apt.totalPrice * 0.3);
      targetCode = apt.trackingCode;
      payerMobile = payerMobile || apt.clientPhone;
      description = `پرداخت بیعانه رزرو ${apt.serviceTitle} (${apt.trackingCode})`;
    } else {
      const wks = await prisma.workshopBooking.findUnique({ where: { id: input.targetId } });
      if (!wks) throw new AppError(404, 'WORKSHOP_BOOKING_NOT_FOUND', 'رزرو ورکشاپ یافت نشد.');
      if (wks.status === 'PAID') {
        throw new AppError(409, 'ALREADY_PAID', 'شهریه این صندلی ورکشاپ پیش‌تر پرداخت شده است.');
      }
      amountToman = wks.paidAmount > 0 ? wks.paidAmount : wks.totalPrice;
      targetCode = wks.trackingCode;
      payerMobile = payerMobile || wks.studentPhone;
      description = `پرداخت ثبت‌نام ورکشاپ صندلی ${wks.seatCode} (${wks.trackingCode})`;
    }

    if (!Number.isInteger(amountToman) || amountToman <= 0) {
      throw new AppError(400, 'INVALID_PAYMENT_AMOUNT', 'مبلغ قابل پرداخت باید بیشتر از صفر باشد.');
    }

    const amountRialBigInt = BigInt(amountToman) * 10n;
    const adapter = createPaymentAdapter(resolvePaymentProviderName());
    const cleanBase = input.baseUrl.replace(/\/$/, '');
    const callbackUrl = `${cleanBase}/api/v1/payments/callback`;

    const gwRes = await adapter.requestPayment({
      amountRial: Number(amountRialBigInt),
      callbackUrl,
      description,
      mobile: payerMobile || undefined,
      orderId: targetCode,
      baseUrl: cleanBase
    });

    if (!gwRes.ok || !gwRes.authority || !gwRes.gatewayUrl) {
      throw new AppError(
        502,
        'PAYMENT_GATEWAY_ERROR',
        gwRes.message || 'اتصال به درگاه بانکی برقرار نشد؛ لطفاً مجدداً تلاش کنید.'
      );
    }

    const expiresAt = new Date(Date.now() + 15 * 60 * 1000);
    const trackingCode = generateTrackingCode('PAY');

    const createdTx = await prisma.$transaction(async (tx) => {
      await tx.paymentTransaction.updateMany({
        where: {
          targetType: input.targetType,
          targetId: input.targetId,
          status: 'INITIATED'
        },
        data: { status: 'EXPIRED', gatewayMessage: 'جایگزین شده با درخواست پرداخت جدید' }
      });

      return tx.paymentTransaction.create({
        data: {
          trackingCode,
          provider: adapter.name,
          targetType: input.targetType,
          targetId: input.targetId,
          amountToman,
          amountRial: amountRialBigInt,
          authority: gwRes.authority!,
          status: 'INITIATED',
          gatewayCode: gwRes.code || '100',
          gatewayMessage: gwRes.message || 'Initiated',
          payerMobile: payerMobile || null,
          description,
          expiresAt
        }
      });
    });

    return {
      ...serializePaymentTx(createdTx),
      gatewayUrl: gwRes.gatewayUrl
    };
  }

  public async handleGatewayCallback(params: {
    authority?: string;
    statusParam?: string;
    successParam?: string;
  }) {
    const authority = (params.authority || '').trim();
    if (!authority) {
      return { outcome: 'not_found' as const, trackingCode: null };
    }

    const tx = await prisma.paymentTransaction.findUnique({ where: { authority } });
    if (!tx) {
      return { outcome: 'not_found' as const, trackingCode: null };
    }

    // Strict Idempotency Guard
    if (tx.status === 'VERIFIED') {
      return {
        outcome: 'success' as const,
        alreadyVerified: true,
        tx: serializePaymentTx(tx)
      };
    }

    // Cancellation detection is provider-specific and MUST NOT be conflated:
    //  - ZarinPal / Mock redirect back with Status=OK on success (anything else = cancel).
    //  - Zibal redirects back with success=1 on success PLUS a numeric `status`
    //    (e.g. 1/2) that is NOT "OK"; treating that status as a cancel signal would
    //    wrongly mark successful Zibal payments CANCELLED and never fulfil the order.
    const statusStr = (params.statusParam || '').trim().toUpperCase();
    let isCancelled: boolean;
    if (tx.provider === 'ZIBAL') {
      isCancelled = params.successParam !== undefined && String(params.successParam).trim() !== '1';
    } else {
      isCancelled = Boolean(statusStr && statusStr !== 'OK');
    }

    if (isCancelled) {
      const cancelled = await prisma.paymentTransaction.update({
        where: { id: tx.id },
        data: {
          status: 'CANCELLED',
          gatewayCode: statusStr || params.successParam || 'CANCELLED',
          gatewayMessage: 'انصراف کاربر در صفحه پرداخت بانکی'
        }
      });
      return {
        outcome: 'cancelled' as const,
        alreadyVerified: false,
        tx: serializePaymentTx(cancelled)
      };
    }

    const adapter = createPaymentAdapter(tx.provider);
    const verifyRes = await adapter.verifyPayment({
      authority: tx.authority,
      amountRial: Number(tx.amountRial)
    });

    if (!verifyRes.verified) {
      const failed = await prisma.paymentTransaction.update({
        where: { id: tx.id },
        data: {
          status: 'FAILED',
          gatewayCode: verifyRes.code || '-1',
          gatewayMessage: verifyRes.message || 'تایید تراکنش توسط درگاه بانکی ناموفق بود'
        }
      });
      return {
        outcome: 'failed' as const,
        alreadyVerified: false,
        tx: serializePaymentTx(failed)
      };
    }

    const resolvedRefId = verifyRes.refId || String(crypto.randomInt(100000000000, 999999999999));

    const txOutcome = await prisma.$transaction(async (txClient) => {
      const claim = await txClient.paymentTransaction.updateMany({
        where: { id: tx.id, status: { not: 'VERIFIED' } },
        data: {
          status: 'VERIFIED',
          refId: resolvedRefId,
          cardPan: verifyRes.cardPan || null,
          gatewayCode: verifyRes.code || '100',
          gatewayMessage: verifyRes.message || 'تراکنش با موفقیت تایید شد',
          verifiedAt: new Date()
        }
      });

      if (claim.count === 0) {
        const current = await txClient.paymentTransaction.findUniqueOrThrow({ where: { id: tx.id } });
        return { alreadyVerified: true, txRecord: current, smsPayload: null };
      }

      let smsPayload:
        | { kind: 'ORDER'; mobile: string; orderCode: string; totalToman: number }
        | { kind: 'APPOINTMENT'; mobile: string; trackingCode: string; dateShamsi: string; timeSlot: string; staffName: string }
        | { kind: 'WORKSHOP'; mobile: string; trackingCode: string; seatCode: string }
        | null = null;

      if (tx.targetType === 'ORDER') {
        const finalizedOrder = await finalizeOrderPaymentInTx(txClient, tx.targetId, resolvedRefId);
        smsPayload = {
          kind: 'ORDER',
          mobile: finalizedOrder.customerPhone,
          orderCode: finalizedOrder.orderCode,
          totalToman: finalizedOrder.totalAmount
        };
      } else if (tx.targetType === 'APPOINTMENT') {
        const updatedApt = await txClient.appointment.update({
          where: { id: tx.targetId },
          data: { paymentStatus: 'DEPOSIT_PAID', status: 'CONFIRMED' }
        });
        smsPayload = {
          kind: 'APPOINTMENT',
          mobile: updatedApt.clientPhone,
          trackingCode: updatedApt.trackingCode,
          dateShamsi: updatedApt.dateShamsi,
          timeSlot: updatedApt.timeSlot,
          staffName: updatedApt.staffName
        };
      } else if (tx.targetType === 'WORKSHOP') {
        const updatedWks = await txClient.workshopBooking.update({
          where: { id: tx.targetId },
          data: { status: 'PAID' }
        });
        if (updatedWks.courseId) {
          await txClient.course.updateMany({
            where: { id: updatedWks.courseId, capacityRemaining: { gt: 0 } },
            data: { capacityRemaining: { decrement: 1 } }
          });
        }
        smsPayload = {
          kind: 'WORKSHOP',
          mobile: updatedWks.studentPhone,
          trackingCode: updatedWks.trackingCode,
          seatCode: updatedWks.seatCode
        };
      }

      const verifiedRow = await txClient.paymentTransaction.findUniqueOrThrow({ where: { id: tx.id } });
      return { alreadyVerified: false, txRecord: verifiedRow, smsPayload };
    });

    if (!txOutcome.alreadyVerified && txOutcome.smsPayload) {
      const s = txOutcome.smsPayload;
      if (s.kind === 'ORDER') {
        await SmsService.sendOrderPaid(s.mobile, { orderCode: s.orderCode, totalToman: s.totalToman });
      } else if (s.kind === 'APPOINTMENT') {
        await SmsService.sendBookingConfirmed(s.mobile, {
          trackingCode: s.trackingCode,
          dateShamsi: s.dateShamsi,
          timeSlot: s.timeSlot,
          staffName: s.staffName
        });
      } else if (s.kind === 'WORKSHOP') {
        await SmsService.sendWorkshopConfirmed(s.mobile, {
          trackingCode: s.trackingCode,
          seatCode: s.seatCode
        });
      }
    }

    return {
      outcome: 'success' as const,
      alreadyVerified: txOutcome.alreadyVerified,
      tx: serializePaymentTx(txOutcome.txRecord)
    };
  }

  public async getReceiptByTrackingCode(trackingCode: string) {
    const code = trackingCode.trim();
    const tx = await prisma.paymentTransaction.findUnique({ where: { trackingCode: code } });
    if (!tx) {
      throw new AppError(404, 'RECEIPT_NOT_FOUND', 'تراکنش یا رسید با این کد رهگیری یافت نشد.');
    }

    let title = tx.description;
    let totalPrice = tx.amountToman;
    let entityTrackingCode = tx.trackingCode;
    let dateLabel = new Date(tx.verifiedAt || tx.createdAt).toLocaleDateString('fa-IR');
    let timeLabel = new Date(tx.verifiedAt || tx.createdAt).toLocaleTimeString('fa-IR', {
      hour: '2-digit',
      minute: '2-digit'
    });
    let staffName: string | null = null;
    let seatCode: string | null = null;

    if (tx.targetType === 'ORDER') {
      const order = await prisma.order.findUnique({
        where: { id: tx.targetId },
        include: { items: true }
      });
      if (order) {
        entityTrackingCode = order.orderCode;
        totalPrice = order.totalAmount;
        title = order.items.map((i) => `${i.title} (×${i.quantity})`).join(' + ') || tx.description;
      }
    } else if (tx.targetType === 'APPOINTMENT') {
      const apt = await prisma.appointment.findUnique({ where: { id: tx.targetId } });
      if (apt) {
        entityTrackingCode = apt.trackingCode;
        totalPrice = apt.totalPrice;
        title = apt.serviceTitle;
        dateLabel = apt.dateShamsi;
        timeLabel = apt.timeSlot;
        staffName = apt.staffName;
      }
    } else if (tx.targetType === 'WORKSHOP') {
      const wks = await prisma.workshopBooking.findUnique({
        where: { id: tx.targetId },
        include: { course: { select: { title: true } } }
      });
      if (wks) {
        entityTrackingCode = wks.trackingCode;
        totalPrice = wks.totalPrice;
        seatCode = wks.seatCode;
        title = `${wks.course?.title || 'ورکشاپ تخصصی سوگند'} (صندلی ${wks.seatCode})`;
      }
    }

    const balanceRemaining =
      tx.status === 'VERIFIED' ? Math.max(0, totalPrice - tx.amountToman) : totalPrice;

    return {
      trackingCode: tx.trackingCode,
      entityTrackingCode,
      status: tx.status,
      provider: tx.provider,
      targetType: tx.targetType,
      targetId: tx.targetId,
      title,
      amountToman: tx.amountToman,
      amountRial: Number(tx.amountRial),
      totalPrice,
      balanceRemaining,
      refId: tx.refId,
      cardPan: tx.cardPan,
      gatewayCode: tx.gatewayCode,
      gatewayMessage: tx.gatewayMessage,
      maskedMobile: maskMobile(tx.payerMobile),
      dateLabel,
      timeLabel,
      staffName,
      seatCode,
      paidAt: (tx.verifiedAt || tx.createdAt).toISOString(),
      retryTarget: {
        targetType: tx.targetType,
        targetId: tx.targetId
      }
    };
  }
}

export const PaymentService = new PaymentServiceImpl();
