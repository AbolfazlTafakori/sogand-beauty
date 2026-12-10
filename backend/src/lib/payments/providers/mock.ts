import crypto from 'node:crypto';
import type {
  PaymentProviderAdapter,
  PaymentRequestInput,
  PaymentRequestResult,
  PaymentVerifyInput,
  PaymentVerifyResult
} from '../types.js';

export class MockPaymentAdapter implements PaymentProviderAdapter {
  public readonly name = 'MOCK' as const;
  public readonly isSandbox = true;

  public isConfigured(): { configured: boolean; missing: string[] } {
    return { configured: true, missing: [] };
  }

  public async requestPayment(input: PaymentRequestInput): Promise<PaymentRequestResult> {
    const authority = `MOCK-${crypto.randomUUID().replace(/-/g, '').slice(0, 14).toUpperCase()}`;
    const base = (input.baseUrl || '').replace(/\/$/, '');
    return {
      ok: true,
      authority,
      gatewayUrl: `${base}/api/v1/payments/mock-gateway?authority=${encodeURIComponent(authority)}`,
      code: '100',
      message: 'Mock Shaparak session initiated'
    };
  }

  public async verifyPayment(input: PaymentVerifyInput): Promise<PaymentVerifyResult> {
    if (!String(input.authority || '').startsWith('MOCK-')) {
      return { verified: false, code: '-1', message: 'Invalid mock authority token' };
    }

    return {
      verified: true,
      refId: String(crypto.randomInt(100000000000, 999999999999)),
      cardPan: '6219-86**-****-4910',
      code: '100',
      message: 'تراکنش آزمایشی شاپرک با موفقیت تایید شد'
    };
  }
}
