import type { SendTemplateInput, SmsConfigStatus, SmsProviderAdapter, SmsSendResult, SmsTemplateName } from '../types.js';
import type { FetchLike } from './kavenegar.js';

function resolveSmsIrTemplateId(templateKey: SmsTemplateName): number {
  const candidates: Record<SmsTemplateName, string | undefined> = {
    OTP: process.env.SMSIR_TEMPLATE_OTP || process.env.SMS_TEMPLATE_OTP,
    BOOKING_CONFIRMED: process.env.SMSIR_TEMPLATE_BOOKING || process.env.SMS_TEMPLATE_BOOKING,
    BOOKING_CANCELLED: process.env.SMSIR_TEMPLATE_BOOKING || process.env.SMS_TEMPLATE_BOOKING,
    ORDER_PAID: process.env.SMSIR_TEMPLATE_ORDER || process.env.SMS_TEMPLATE_ORDER,
    ORDER_SHIPPED: process.env.SMSIR_TEMPLATE_ORDER || process.env.SMS_TEMPLATE_ORDER,
    WORKSHOP_CONFIRMED: process.env.SMSIR_TEMPLATE_WORKSHOP || process.env.SMS_TEMPLATE_WORKSHOP,
    TEST: process.env.SMSIR_TEMPLATE_TEST || process.env.SMSIR_TEMPLATE_OTP || process.env.SMS_TEMPLATE_OTP
  };
  const parsed = Number((candidates[templateKey] || '').trim());
  return Number.isInteger(parsed) && parsed > 0 ? parsed : 0;
}

export class SmsIrAdapter implements SmsProviderAdapter {
  public readonly name = 'SMSIR' as const;
  private readonly fetchFn: FetchLike;

  constructor(fetchFn: FetchLike = globalThis.fetch) {
    this.fetchFn = fetchFn;
  }

  public isConfigured(): SmsConfigStatus {
    const missing: string[] = [];
    const apiKey = (process.env.SMSIR_API_KEY || process.env.SMS_API_KEY || '').trim();
    if (!apiKey) missing.push('SMSIR_API_KEY');
    if (resolveSmsIrTemplateId('OTP') <= 0) missing.push('SMSIR_TEMPLATE_OTP');
    return { configured: missing.length === 0, missing };
  }

  public async sendTemplate(input: SendTemplateInput): Promise<SmsSendResult> {
    const apiKey = (process.env.SMSIR_API_KEY || process.env.SMS_API_KEY || '').trim();
    if (!apiKey) {
      return { ok: false, status: 'FAILED', errorMessage: 'SMSIR_API_KEY is not configured' };
    }

    const templateId = resolveSmsIrTemplateId(input.templateKey);
    if (templateId <= 0) {
      return { ok: false, status: 'FAILED', errorMessage: `Numeric SMS.ir templateId missing for ${input.templateKey}` };
    }

    const parameters = input.parameters?.length
      ? input.parameters
      : input.tokens.map((val, idx) => ({ name: idx === 0 ? 'CODE' : `PARAM${idx + 1}`, value: String(val) }));

    try {
      const response = await this.fetchFn('https://api.sms.ir/v1/send/verify', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          Accept: 'application/json',
          'x-api-key': apiKey
        },
        body: JSON.stringify({
          mobile: input.recipient,
          templateId,
          parameters
        }),
        signal: AbortSignal.timeout(8000)
      });

      const payload = (await response.json().catch(() => ({}))) as {
        status?: number;
        message?: string;
        data?: { messageId?: number | string };
      };

      if (response.ok && payload?.status === 1) {
        return {
          ok: true,
          status: 'SENT',
          providerMessageId: payload.data?.messageId !== undefined ? String(payload.data.messageId) : undefined
        };
      }

      return {
        ok: false,
        status: 'FAILED',
        errorMessage: payload?.message || `HTTP ${response.status}`
      };
    } catch (err) {
      return {
        ok: false,
        status: 'FAILED',
        errorMessage: err instanceof Error ? err.message : 'SMS.ir network error'
      };
    }
  }
}
