import crypto from 'node:crypto';
import type { SendTemplateInput, SmsConfigStatus, SmsProviderAdapter, SmsSendResult } from '../types.js';

export class ConsoleSmsAdapter implements SmsProviderAdapter {
  public readonly name = 'CONSOLE' as const;

  public isConfigured(): SmsConfigStatus {
    return { configured: true, missing: [] };
  }

  public async sendTemplate(input: SendTemplateInput): Promise<SmsSendResult> {
    if (process.env.NODE_ENV !== 'test') {
      console.info(
        JSON.stringify({
          tag: 'SMS_SIMULATED',
          templateKey: input.templateKey,
          recipient: input.recipient,
          preview: input.maskedPreview
        })
      );
    }

    return {
      ok: true,
      status: 'SIMULATED',
      providerMessageId: `SIM-${crypto.randomInt(100000, 999999)}`
    };
  }
}
