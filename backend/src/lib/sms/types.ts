export type SmsProviderName = 'KAVENEGAR' | 'SMSIR' | 'CONSOLE';

export type SmsTemplateName =
  | 'OTP'
  | 'BOOKING_CONFIRMED'
  | 'BOOKING_CANCELLED'
  | 'ORDER_PAID'
  | 'ORDER_SHIPPED'
  | 'WORKSHOP_CONFIRMED'
  | 'TEST';

export interface SmsParameter {
  name: string;
  value: string;
}

export interface SendTemplateInput {
  recipient: string;
  templateKey: SmsTemplateName;
  tokens: string[];
  parameters?: SmsParameter[];
  maskedPreview: string;
}

export interface SmsSendResult {
  ok: boolean;
  status: 'SENT' | 'FAILED' | 'SIMULATED';
  providerMessageId?: string;
  errorMessage?: string;
}

export interface SmsConfigStatus {
  configured: boolean;
  missing: string[];
}

export interface SmsProviderAdapter {
  readonly name: SmsProviderName;
  isConfigured(): SmsConfigStatus;
  sendTemplate(input: SendTemplateInput): Promise<SmsSendResult>;
}
