import type { SendTemplateInput, SmsConfigStatus, SmsProviderAdapter, SmsSendResult, SmsTemplateName } from '../types.js';

export type FetchLike = typeof fetch;

function resolveKavenegarTemplate(templateKey: SmsTemplateName): string {
  switch (templateKey) {
    case 'OTP':
      return (process.env.SMS_TEMPLATE_OTP || '').trim();
    case 'BOOKING_CONFIRMED':
    case 'BOOKING_CANCELLED':
      return (process.env.SMS_TEMPLATE_BOOKING || '').trim();
    case 'ORDER_PAID':
    case 'ORDER_SHIPPED':
      return (process.env.SMS_TEMPLATE_ORDER || '').trim();
    case 'WORKSHOP_CONFIRMED':
      return (process.env.SMS_TEMPLATE_WORKSHOP || '').trim();
    case 'TEST':
      return (process.env.SMS_TEMPLATE_TEST || process.env.SMS_TEMPLATE_OTP || '').trim();
  }
}

function sanitizeLookupToken(raw: string): string {
  return String(raw || '').trim().replace(/\s+/g, '_') || '-';
}

export class KavenegarSmsAdapter implements SmsProviderAdapter {
  public readonly name = 'KAVENEGAR' as const;
  private readonly fetchFn: FetchLike;

  constructor(fetchFn: FetchLike = globalThis.fetch) {
    this.fetchFn = fetchFn;
  }

  public isConfigured(): SmsConfigStatus {
    const missing: string[] = [];
    const apiKey = (process.env.KAVENEGAR_API_KEY || process.env.SMS_API_KEY || '').trim();
    if (!apiKey) missing.push('KAVENEGAR_API_KEY');
    if (!(process.env.SMS_TEMPLATE_OTP || '').trim()) missing.push('SMS_TEMPLATE_OTP');
    return { configured: missing.length === 0, missing };
  }

  public async sendTemplate(input: SendTemplateInput): Promise<SmsSendResult> {
    const apiKey = (process.env.KAVENEGAR_API_KEY || process.env.SMS_API_KEY || '').trim();
    if (!apiKey) {
      return { ok: false, status: 'FAILED', errorMessage: 'KAVENEGAR_API_KEY is not configured' };
    }

    const template = resolveKavenegarTemplate(input.templateKey) || `sogand-${input.templateKey.toLowerCase()}`;
    const form = new URLSearchParams();
    form.set('receptor', input.recipient);
    form.set('template', template);
    if (input.tokens[0]) form.set('token', sanitizeLookupToken(input.tokens[0]));
    if (input.tokens[1]) form.set('token2', sanitizeLookupToken(input.tokens[1]));
    if (input.tokens[2]) form.set('token3', sanitizeLookupToken(input.tokens[2]));

    const endpoint = `https://api.kavenegar.com/v1/${encodeURIComponent(apiKey)}/verify/lookup.json`;

    try {
      const response = await this.fetchFn(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded; charset=utf-8' },
        body: form.toString(),
        signal: AbortSignal.timeout(8000)
      });

      const payload = (await response.json().catch(() => ({}))) as {
        return?: { status?: number; message?: string };
        entries?: Array<{ messageid?: number | string }>;
      };

      const apiStatus = payload?.return?.status;
      if (response.ok && (apiStatus === 200 || apiStatus === undefined)) {
        const msgId = payload?.entries?.[0]?.messageid;
        return {
          ok: true,
          status: 'SENT',
          providerMessageId: msgId !== undefined ? String(msgId) : undefined
        };
      }

      return {
        ok: false,
        status: 'FAILED',
        errorMessage: payload?.return?.message || `HTTP ${response.status}`
      };
    } catch (err) {
      return {
        ok: false,
        status: 'FAILED',
        errorMessage: err instanceof Error ? err.message : 'Kavenegar network error'
      };
    }
  }
}
