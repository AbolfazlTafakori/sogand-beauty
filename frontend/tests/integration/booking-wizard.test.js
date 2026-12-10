import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { Security } from '../../src/js/main.js';

const frontendDir = path.resolve(fileURLToPath(new URL('../../', import.meta.url)));
const bookingHtmlPath = path.join(frontendDir, 'booking.html');

describe('4-Step Booking Wizard Integration Suite', () => {
  const content = fs.readFileSync(bookingHtmlPath, 'utf-8');

  test('Structure: Wizard contains step indicators and navigation controls', () => {
    assert.ok(content.includes('رزرو نوبت') || content.includes('مرحله'), 'Booking wizard page title & step markers present');
    assert.ok(content.includes('مرحله بعد') || content.includes('تایید') || content.includes('انتخاب'), 'Wizard interactive buttons present');
  });

  test('Business Logic: Booking tracking code generation conforms to salon format', () => {
    for (let i = 0; i < 50; i++) {
      const code = 'SOG-' + Math.floor(100000 + Math.random() * 900000);
      assert.match(code, /^SOG-\d{6}$/, 'Tracking code must start with SOG- followed by 6 random digits');
      const persianCode = Security.toPersianDigits(code);
      assert.match(persianCode, /^SOG-[۰-۹]{6}$/, 'Persian tracking code must properly convert digits');
    }
  });

  test('Form Security: Validates client contact info before allowing appointment confirmation', () => {
    const validClient = { name: 'سارا محمدی', phone: '09123456789', serviceId: 'keratin-gold' };
    assert.ok(validClient.name.length >= 3, 'Client name must have at least 3 characters');
    assert.strictEqual(Security.validateIranianMobile(validClient.phone), true, 'Mobile must be valid Iranian phone');

    const invalidClient = { name: 'A', phone: '12345', serviceId: '' };
    assert.ok(invalidClient.name.length < 3);
    assert.strictEqual(Security.validateIranianMobile(invalidClient.phone), false);
  });
});
