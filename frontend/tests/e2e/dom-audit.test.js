import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const frontendDir = path.resolve(fileURLToPath(new URL('../../', import.meta.url)));

describe('HTML5, RTL & Accessibility DOM Audit Suite', () => {
  const htmlFiles = fs.readdirSync(frontendDir).filter(f => f.endsWith('.html'));

  htmlFiles.forEach(file => {
    describe(`DOM Health: ${file}`, () => {
      const content = fs.readFileSync(path.join(frontendDir, file), 'utf-8');

      test('HTML5 Doctype and Root RTL Language', () => {
        assert.ok(content.startsWith('<!DOCTYPE html>') || content.includes('<!DOCTYPE html>'), 'Must start with valid HTML5 Doctype');
        assert.ok(content.includes('dir="rtl"'), 'Must specify dir="rtl" for Persian reading direction');
        assert.ok(content.includes('lang="fa"'), 'Must specify lang="fa" for Persian language localization');
      });

      test('Charset and Viewport Meta Tags', () => {
        assert.ok(content.includes('charset="utf-8"') || content.includes("charset='utf-8'") || content.includes('charset=utf-8'), 'Must declare UTF-8 charset');
        assert.ok(content.includes('name="viewport"'), 'Must include mobile responsive viewport meta tag');
      });

      test('Security Headers and Meta Tags', () => {
        assert.ok(content.includes('X-Content-Type-Options') && content.includes('nosniff'), 'Must have nosniff security header');
        assert.ok(content.includes('strict-origin-when-cross-origin'), 'Must specify strict-origin-when-cross-origin referrer policy');
      });

      test('Theme CSS & Module Scripts Integration', () => {
        assert.ok(content.includes('src/css/theme.css'), 'Must link custom theme stylesheet');
        assert.ok(content.includes('src/js/main.js'), 'Must load main interactive module');
        assert.ok(content.includes('src/js/navigator.js'), 'Must load floating screen navigator widget');
      });

      test('Image Asset Validity: No empty image sources', () => {
        const emptySrc = content.match(/<img[^>]*src=["']\s*["']/g);
        assert.strictEqual(emptySrc, null, 'Must not contain empty src attributes on image tags');
      });

      test('Header and Footer Architectural Guardrail', () => {
        const adminFiles = [
          'admin-calendar.html', 'admin-cms.html', 'admin-login.html', 'admin-orders.html',
          'admin-quick-booking.html', 'admin-reception.html', 'admin-roles.html', 'admin-services.html',
          'client-crm.html', 'client-profile.html',
          'inventory.html', 'inventory-advanced.html',
          'pos-cashier.html',
          'staff-commission.html', 'staff-portal.html', 'staff-shifts.html'
        ];

        const headerMatches = content.match(/<header[\s>]/gi) || [];
        const footerMatches = content.match(/<footer[\s>]/gi) || [];

        if (adminFiles.includes(file)) {
          assert.strictEqual(footerMatches.length, 0, `${file} is an internal admin page and must contain ZERO public footers`);
          assert.strictEqual(headerMatches.length, 0, `${file} is an internal admin page and must contain ZERO top marketing headers`);
        } else {
          assert.strictEqual(headerMatches.length, 1, `${file} is a public page and must contain strictly ONE canonical header`);
          assert.strictEqual(footerMatches.length, 1, `${file} is a public page and must contain strictly ONE canonical footer`);
        }
      });
    });
  });
});
