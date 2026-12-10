export type PaymentProviderName = 'ZARINPAL' | 'ZIBAL' | 'MOCK';

export interface PaymentRequestInput {
  amountRial: number;
  callbackUrl: string;
  description: string;
  mobile?: string;
  orderId?: string;
  baseUrl?: string;
}

export interface PaymentRequestResult {
  ok: boolean;
  authority?: string;
  gatewayUrl?: string;
  code?: string;
  message?: string;
}

export interface PaymentVerifyInput {
  authority: string;
  amountRial: number;
}

export interface PaymentVerifyResult {
  verified: boolean;
  refId?: string;
  cardPan?: string;
  code?: string;
  message?: string;
}

export interface PaymentProviderAdapter {
  readonly name: PaymentProviderName;
  readonly isSandbox: boolean;
  isConfigured(): { configured: boolean; missing: string[] };
  requestPayment(input: PaymentRequestInput): Promise<PaymentRequestResult>;
  verifyPayment(input: PaymentVerifyInput): Promise<PaymentVerifyResult>;
}
