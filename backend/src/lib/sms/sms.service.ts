import type { FastifyBaseLogger } from 'fastify';
import { prisma } from '../prisma.js';
import { AppError } from '../errors.js';
import { formatTomanPersian, normalizeIranianMobile } from '../auth.js';
import { ConsoleSmsAdapter } from './providers/console.js';
import { KavenegarSmsAdapter } from './providers/kavenegar.js';
import { SmsIrAdapter } from './providers/smsir.js';
import type { SendTemplateInput, SmsProviderAdapter, SmsProviderName } from './types.js';

export function resolveSmsProviderName(): SmsProviderName {
  const raw = (process.env.SMS_PROVIDER || 'console').trim().toLowerCase();
  if (raw === 'kavenegar') return 'KAVENEGAR';
  if (raw === 'smsir' || raw === 'sms.ir') return 'SMSIR';
  return 'CONSOLE';
}

export function createSmsAdapter(providerName: SmsProviderName = resolveSmsProviderName()): SmsProviderAdapter {
  switch (providerName) {
    case 'KAVENEGAR':
      return new KavenegarSmsAdapter();
    case 'SMSIR':
      return new SmsIrAdapter();
    default:
      return new ConsoleSmsAdapter();
  }
}

export function validateSmsStartupConfig(logger?: FastifyBaseLogger): void {
  const provider = resolveSmsProviderName();
  const adapter = createSmsAdapter(provider);
  const status = adapter.isConfigured();

  if (process.env.NODE_ENV === 'production' && provider !== 'CONSOLE' && !status.configured) {
    const msg = `SMS provider ${provider} is active in production but missing env vars: ${status.missing.join(', ')}`;
    if (logger) logger.warn({ smsMissingEnv: status.missing, provider }, msg);
    else console.warn(msg);
  }
}

class SmsServiceImpl {
  private getAdapter(): SmsProviderAdapter {
    return createSmsAdapter(resolveSmsProviderName());
  }

  public getStatusSnapshot() {
    const adapter = this.getAdapter();
    const cfg = adapter.isConfigured();
    return {
      provider: adapter.name,
      configured: cfg.configured,
      missingEnvVars: cfg.missing
    };
  }

  private async dispatchAndLog(input: SendTemplateInput) {
    const adapter = this.getAdapter();
    const recipient = normalizeIranianMobile(input.recipient);
    const result = await adapter.sendTemplate({ ...input, recipient });

    const logEntry = await prisma.smsLog.create({
      data: {
        provider: adapter.name,
        templateKey: input.templateKey,
        recipient,
        maskedPreview: input.maskedPreview,
        status: result.status,
        providerMessageId: result.providerMessageId || null,
        errorMessage: result.errorMessage || null
      }
    });

    return { result, log: logEntry };
  }

  public async sendOtp(mobile: string, code: string) {
    const { result, log } = await this.dispatchAndLog({
      recipient: mobile,
      templateKey: 'OTP',
      tokens: [code],
      parameters: [{ name: 'CODE', value: code }],
      maskedPreview: 'کد تایید ورود به سالن و آکادمی سوگند: *****'
    });

    if (process.env.NODE_ENV === 'production' && !result.ok) {
      throw new AppError(
        503,
        'SMS_DELIVERY_FAILED',
        'ارسال پیامک کد تایید با خطای سرویس‌دهنده پیامکی مواجه شد؛ لطفاً دقایقی دیگر تلاش کنید.'
      );
    }

    return { result, log };
  }

  public async sendBookingConfirmed(
    mobile: string,
    info: { trackingCode: string; dateShamsi: string; timeSlot: string; staffName: string }
  ): Promise<void> {
    try {
      await this.dispatchAndLog({
        recipient: mobile,
        templateKey: 'BOOKING_CONFIRMED',
        tokens: [info.trackingCode, `${info.dateShamsi}_${info.timeSlot}`, info.staffName],
        parameters: [
          { name: 'TRACKING', value: info.trackingCode },
          { name: 'DATETIME', value: `${info.dateShamsi} ${info.timeSlot}` },
          { name: 'ARTIST', value: info.staffName }
        ],
        maskedPreview: `نوبت شما در سالن سوگند با کد ${info.trackingCode} برای تاریخ ${info.dateShamsi} ساعت ${info.timeSlot} تایید شد.`
      });
    } catch (err) {
      console.error('Non-blocking SMS booking confirmation failed:', err);
    }
  }

  public async sendBookingCancelled(mobile: string, info: { trackingCode: string }): Promise<void> {
    try {
      await this.dispatchAndLog({
        recipient: mobile,
        templateKey: 'BOOKING_CANCELLED',
        tokens: [info.trackingCode, 'لغو_شد'],
        parameters: [
          { name: 'TRACKING', value: info.trackingCode },
          { name: 'STATUS', value: 'لغو شد' }
        ],
        maskedPreview: `نوبت با کد رهگیری ${info.trackingCode} در سامانه سوگند لغو شد.`
      });
    } catch (err) {
      console.error('Non-blocking SMS booking cancellation failed:', err);
    }
  }

  public async sendOrderPaid(mobile: string, info: { orderCode: string; totalToman: number }): Promise<void> {
    try {
      const formattedAmount = formatTomanPersian(info.totalToman);
      await this.dispatchAndLog({
        recipient: mobile,
        templateKey: 'ORDER_PAID',
        tokens: [info.orderCode, formattedAmount],
        parameters: [
          { name: 'ORDER', value: info.orderCode },
          { name: 'AMOUNT', value: formattedAmount }
        ],
        maskedPreview: `سفارش فروشگاه ${info.orderCode} به مبلغ ${formattedAmount} تومان تایید و ثبت گردید.`
      });
    } catch (err) {
      console.error('Non-blocking SMS order paid failed:', err);
    }
  }

  public async sendOrderShipped(
    mobile: string,
    info: { orderCode: string; postalTrackingCode?: string | null }
  ): Promise<void> {
    try {
      const track = info.postalTrackingCode || info.orderCode;
      await this.dispatchAndLog({
        recipient: mobile,
        templateKey: 'ORDER_SHIPPED',
        tokens: [info.orderCode, track],
        parameters: [
          { name: 'ORDER', value: info.orderCode },
          { name: 'POSTAL', value: track }
        ],
        maskedPreview: `سفارش ${info.orderCode} ارسال شد. کد رهگیری پستی: ${track}`
      });
    } catch (err) {
      console.error('Non-blocking SMS order shipped failed:', err);
    }
  }

  public async sendWorkshopConfirmed(
    mobile: string,
    info: { trackingCode: string; seatCode: string }
  ): Promise<void> {
    try {
      await this.dispatchAndLog({
        recipient: mobile,
        templateKey: 'WORKSHOP_CONFIRMED',
        tokens: [info.trackingCode, info.seatCode],
        parameters: [
          { name: 'TRACKING', value: info.trackingCode },
          { name: 'SEAT', value: info.seatCode }
        ],
        maskedPreview: `رزرو صندلی ${info.seatCode} ورکشاپ تخصصی سوگند با کد ${info.trackingCode} نهایی شد.`
      });
    } catch (err) {
      console.error('Non-blocking SMS workshop confirmed failed:', err);
    }
  }

  public async sendTestSms(mobile: string) {
    return this.dispatchAndLog({
      recipient: mobile,
      templateKey: 'TEST',
      tokens: ['SOGAND-TEST'],
      parameters: [{ name: 'CODE', value: 'SOGAND-TEST' }],
      maskedPreview: 'پیامک تست ارتباط سرویس پیامکی سالن و آکادمی سوگند (Gloss Dream)'
    });
  }
}

export const SmsService = new SmsServiceImpl();
