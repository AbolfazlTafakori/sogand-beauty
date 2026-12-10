import type {
  PaymentProviderAdapter,
  PaymentRequestInput,
  PaymentRequestResult,
  PaymentVerifyInput,
  PaymentVerifyResult
} from '../types.js';
import type { FetchLike } from '../../sms/providers/kavenegar.js';

export class ZibalAdapter implements PaymentProviderAdapter {
  public readonly name = 'ZIBAL' as const;
  private readonly fetchFn: FetchLike;

  constructor(fetchFn: FetchLike = globalThis.fetch) {
    this.fetchFn = fetchFn;
  }

  private getMerchant(): string {
    return (process.env.ZIBAL_MERCHANT || '').trim();
  }

  public get isSandbox(): boolean {
    return this.getMerchant().toLowerCase() === 'zibal';
  }

  public isConfigured(): { configured: boolean; missing: string[] } {
    const missing: string[] = [];
    if (!this.getMerchant()) missing.push('ZIBAL_MERCHANT');
    return { configured: missing.length === 0, missing };
  }

  public async requestPayment(input: PaymentRequestInput): Promise<PaymentRequestResult> {
    const merchant = this.getMerchant();
    if (!merchant) {
      return { ok: false, code: 'NO_MERCHANT', message: 'ZIBAL_MERCHANT is not configured' };
    }

    try {
      const response = await this.fetchFn('https://gateway.zibal.ir/v1/request', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({
          merchant,
          amount: input.amountRial,
          callbackUrl: input.callbackUrl,
          description: input.description,
          ...(input.orderId ? { orderId: input.orderId } : {}),
          ...(input.mobile ? { mobile: input.mobile } : {})
        }),
        signal: AbortSignal.timeout(10000)
      });

      const payload = (await response.json().catch(() => ({}))) as {
        trackId?: number | string;
        result?: number;
        message?: string;
      };

      if (response.ok && payload?.result === 100 && payload?.trackId !== undefined) {
        const trackId = String(payload.trackId);
        return {
          ok: true,
          authority: trackId,
          gatewayUrl: `https://gateway.zibal.ir/start/${trackId}`,
          code: String(payload.result),
          message: payload.message || 'success'
        };
      }

      return {
        ok: false,
        code: String(payload?.result ?? response.status),
        message: payload?.message || `HTTP ${response.status}`
      };
    } catch (err) {
      return {
        ok: false,
        code: 'NETWORK_ERROR',
        message: err instanceof Error ? err.message : 'Zibal request error'
      };
    }
  }

  public async verifyPayment(input: PaymentVerifyInput): Promise<PaymentVerifyResult> {
    const merchant = this.getMerchant();
    if (!merchant) {
      return { verified: false, code: 'NO_MERCHANT', message: 'ZIBAL_MERCHANT is not configured' };
    }

    const numericTrack = Number(input.authority);
    const trackId = Number.isFinite(numericTrack) && numericTrack > 0 ? numericTrack : input.authority;

    try {
      const response = await this.fetchFn('https://gateway.zibal.ir/v1/verify', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({
          merchant,
          trackId
        }),
        signal: AbortSignal.timeout(10000)
      });

      const payload = (await response.json().catch(() => ({}))) as {
        result?: number;
        message?: string;
        refNumber?: number | string;
        cardNumber?: string;
        paidAt?: string;
        amount?: number;
      };

      if (response.ok && (payload?.result === 100 || payload?.result === 201)) {
        return {
          verified: true,
          refId: payload.refNumber !== undefined ? String(payload.refNumber) : String(trackId),
          cardPan: payload.cardNumber,
          code: String(payload.result),
          message: payload.message || 'Verified'
        };
      }

      return {
        verified: false,
        code: String(payload?.result ?? response.status),
        message: payload?.message || `HTTP ${response.status}`
      };
    } catch (err) {
      return {
        verified: false,
        code: 'NETWORK_ERROR',
        message: err instanceof Error ? err.message : 'Zibal verify error'
      };
    }
  }
}
