import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import { Security } from '../../src/js/main.js';

describe('Security & Input Sanitization Suite', () => {
  test('XSS Injection Prevention: sanitizeHTML escapes dangerous script and HTML tags', () => {
    const malicious = '<script>alert("xss")</script><img src="x" onerror="evil()" />';
    const sanitized = Security.sanitizeHTML(malicious);
    assert.ok(!sanitized.includes('<script>'), 'Must not contain unescaped script tag');
    assert.ok(!sanitized.includes('onerror="evil()"'), 'Must escape event handlers');
    assert.strictEqual(sanitized, '&lt;script&gt;alert(&quot;xss&quot;)&lt;/script&gt;&lt;img src=&quot;x&quot; onerror=&quot;evil()&quot; /&gt;');
  });

  test('XSS Injection Prevention: sanitizeHTML handles empty, null or undefined input', () => {
    assert.strictEqual(Security.sanitizeHTML(''), '');
    assert.strictEqual(Security.sanitizeHTML(null), '');
    assert.strictEqual(Security.sanitizeHTML(undefined), '');
  });

  test('Mobile Validation: Iranian mobile numbers with standard 09 format', () => {
    assert.strictEqual(Security.validateIranianMobile('09123456789'), true);
    assert.strictEqual(Security.validateIranianMobile('09351112233'), true);
    assert.strictEqual(Security.validateIranianMobile('09019998877'), true);
  });

  test('Mobile Validation: International Iranian prefix formats (+98 / 0098)', () => {
    assert.strictEqual(Security.validateIranianMobile('+989123456789'), true);
    assert.strictEqual(Security.validateIranianMobile('00989123456789'), true);
    assert.strictEqual(Security.validateIranianMobile('+98 912 345 6789'), true);
  });

  test('Mobile Validation: Invalid numbers and edge cases', () => {
    assert.strictEqual(Security.validateIranianMobile('02188776655'), false, 'Landline must fail');
    assert.strictEqual(Security.validateIranianMobile('0912'), false, 'Short number must fail');
    assert.strictEqual(Security.validateIranianMobile('091234567890'), false, 'Long number must fail');
    assert.strictEqual(Security.validateIranianMobile('0912abc6789'), false, 'Alphabetic characters must fail');
    assert.strictEqual(Security.validateIranianMobile(''), false, 'Empty string must fail');
  });

  test('Persian Digits Conversion: accurate mapping from Latin to Persian glyphs', () => {
    assert.strictEqual(Security.toPersianDigits('1234567890'), '۱۲۳۴۵۶۷۸۹۰');
    assert.strictEqual(Security.toPersianDigits('SOG-98234'), 'SOG-۹۸۲۳۴');
  });

  test('Toman Formatting: correctly formats currency with separators and Persian digits', () => {
    const formatted = Security.formatToman(2500000);
    assert.ok(formatted.includes('تومان'), 'Must include currency suffix');
    assert.strictEqual(Security.formatToman('not-a-number'), '۰');
  });
});
