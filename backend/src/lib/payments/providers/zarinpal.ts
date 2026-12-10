import type {
  PaymentProviderAdapter,
  PaymentRequestInput,
  PaymentRequestResult,
  PaymentVerifyInput,
  PaymentVerifyResult
} from '../types.js';
import type { FetchLike } from '../../sms/providers/kavenegar.js';

export class ZarinPalAdapter implements PaymentProviderAdapter {
  public readonly name = 'ZARINPAL' as const;
  private readonly fetchFn: FetchLike;

  constructor(fetchFn: FetchLike = globalThis.fetch) {
    this.fetchFn = fetchFn;
  }

  public get isSandbox(): boolean {
    return String(process.env.ZARINPAL_SANDBOX || 'false').trim().toLowerCase() === 'true';
  }

  private getMerchantId(): string {
    const raw = (process.env.ZARINPAL_MERCHANT_ID || '').trim();
    if (!raw && this.isSandbox) {
      return '00000000-0000-0000-0000-000000000000';
    }
    return raw;
  }

  private getApiBase(): string {
    return this.isSandbox
      ? 'https://sandbox.zarinpal.com/pg/v4/payment'
      : 'https://payment.zarinpal.com/pg/v4/payment';
  }

  private getStartPayBase(): string {
    return this.isSandbox
      ? 'https://sandbox.zarinpal.com/pg/StartPay'
      : 'https://payment.zarinpal.com/pg/StartPay';
  }

  public isConfigured(): { configured: boolean; missing: string[] } {
    const missing: string[] = [];
    if (!(process.env.ZARINPAL_MERCHANT_ID || '').trim() && !this.isSandbox) {
      missing.push('ZARINPAL_MERCHANT_ID');
    }
    return { configured: missing.length === 0, missing };
  }

  public async requestPayment(input: PaymentRequestInput): Promise<PaymentRequestResult> {
    const merchantId = this.getMerchantId();
    if (!merchantId) {
      return { ok: false, code: 'NO_MERCHANT', message: 'ZARINPAL_MERCHANT_ID is not configured' };
    }

    const body = {
      merchant_id: merchantId,
      amount: input.amountRial,
      currency: 'IRR',
      callback_url: input.callbackUrl,
      description: input.description,
      metadata: {
        ...(input.mobile ? { mobile: input.mobile } : {}),
        ...(input.orderId ? { order_id: input.orderId } : {})
      }
    };

    try {
      const response = await this.fetchFn(`${this.getApiBase()}/request.json`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(body),
        signal: AbortSignal.timeout(10000)
      });

      const payload = (await response.json().catch(() => ({}))) as {
        data?: { code?: number; message?: string; authority?: string };
        errors?: { code?: number; message?: string };
      };

      const code = payload?.data?.code;
      const authority = payload?.data?.authority;
      if (response.ok && code === 100 && authority) {
        return {
          ok: true,
          authority,
          gatewayUrl: `${this.getStartPayBase()}/${authority}`,
          code: String(code),
          message: payload.data?.message || 'OK'
        };
      }

      return {
        ok: false,
        code: String(payload?.errors?.code ?? code ?? response.status),
        message: payload?.errors?.message || payload?.data?.message || `HTTP ${response.status}`
      };
    } catch (err) {
      return {
        ok: false,
        code: 'NETWORK_ERROR',
        message: err instanceof Error ? err.message : 'ZarinPal request error'
      };
    }
  }

  public async verifyPayment(input: PaymentVerifyInput): Promise<PaymentVerifyResult> {
    const merchantId = this.getMerchantId();
    if (!merchantId) {
      return { verified: false, code: 'NO_MERCHANT', message: 'ZARINPAL_MERCHANT_ID is not configured' };
    }

    try {
      const response = await this.fetchFn(`${this.getApiBase()}/verify.json`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({
          merchant_id: merchantId,
          amount: input.amountRial,
          authority: input.authority
        }),
        signal: AbortSignal.timeout(10000)
      });

      const payload = (await response.json().catch(() => ({}))) as {
        data?: { code?: number; message?: string; ref_id?: number | string; card_pan?: string };
        errors?: { code?: number; message?: string };
      };

      const code = payload?.data?.code;
      if (response.ok && (code === 100 || code === 101)) {
        return {
          verified: true,
          refId: payload.data?.ref_id !== undefined ? String(payload.data.ref_id) : undefined,
          cardPan: payload.data?.card_pan,
          code: String(code),
          message: payload.data?.message || 'Verified'
        };
      }

      return {
        verified: false,
        code: String(payload?.errors?.code ?? code ?? response.status),
        message: payload?.errors?.message || payload?.data?.message || `HTTP ${response.status}`
      };
    } catch (err) {
      return {
        verified: false,
        code: 'NETWORK_ERROR',
        message: err instanceof Error ? err.message : 'ZarinPal verify error'
      };
    }
  }
}
