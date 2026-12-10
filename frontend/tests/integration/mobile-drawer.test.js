import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

describe('Mobile Navigation Drawer Component Suite', () => {
  const frontendDir = path.resolve(fileURLToPath(new URL('../../', import.meta.url)));
  const adminFiles = [
    'admin-calendar.html', 'admin-cms.html', 'admin-login.html', 'admin-orders.html',
    'admin-quick-booking.html', 'admin-reception.html', 'admin-roles.html', 'admin-services.html',
    'client-crm.html', 'client-profile.html',
    'inventory.html', 'inventory-advanced.html',
    'pos-cashier.html',
    'staff-commission.html', 'staff-portal.html', 'staff-shifts.html'
  ];

  const publicFiles = fs.readdirSync(frontendDir)
    .filter(f => f.endsWith('.html') && !adminFiles.includes(f));

  test('Public Pages Count: Exactly 26 public pages with mobile navigation', () => {
    assert.strictEqual(publicFiles.length, 26, 'Should have exactly 26 public pages');
  });

  publicFiles.forEach(file => {
    test(`Drawer Structure in: ${file}`, () => {
      const content = fs.readFileSync(path.join(frontendDir, file), 'utf-8');

      // Hamburger button
      assert.ok(content.includes('id="mobileMenuBtn"') || content.includes('data-mobile-menu-btn'), `${file} must contain mobile menu button with clear ID/data attribute`);

      // Backdrop overlay
      assert.ok(content.includes('id="mobileNavBackdrop"'), `${file} must contain #mobileNavBackdrop`);
      assert.ok(content.includes('bg-slate-900/50') && content.includes('backdrop-blur-xs'), `${file} backdrop must use slate-900/50 and backdrop-blur-xs`);

      // Drawer component
      assert.ok(content.includes('id="mobileNavDrawer"'), `${file} must contain #mobileNavDrawer`);
      assert.ok(content.includes('fixed inset-y-0 right-0') && (content.includes('w-80') || content.includes('w-72')) && content.includes('translate-x-full'), `${file} drawer must have sliding RTL classes`);

      // Close button
      assert.ok(content.includes('id="closeMobileNavBtn"'), `${file} must contain close button #closeMobileNavBtn`);

      // Mandatory Links
      assert.ok(content.includes('href="index.html"'), `${file} drawer must include link to index.html`);
      assert.ok(content.includes('href="services.html"'), `${file} drawer must include link to services.html`);
      assert.ok(content.includes('href="shop.html"'), `${file} drawer must include link to shop.html`);
      assert.ok(content.includes('href="courses.html"'), `${file} drawer must include link to courses.html`);
      assert.ok(content.includes('href="gallery.html"'), `${file} drawer must include link to gallery.html`);
      assert.ok(content.includes('href="booking.html"'), `${file} drawer must include link to booking.html`);
    });
  });

  test('JavaScript Engine: main.js includes setupMobileDrawer with open/close/toggle methods', () => {
    const mainJs = fs.readFileSync(path.join(frontendDir, 'src/js/main.js'), 'utf-8');
    assert.ok(mainJs.includes('setupMobileDrawer'), 'main.js must define setupMobileDrawer');
    assert.ok(mainJs.includes('openDrawer'), 'setupMobileDrawer must implement openDrawer');
    assert.ok(mainJs.includes('closeDrawer'), 'setupMobileDrawer must implement closeDrawer');
    assert.ok(mainJs.includes('toggleDrawer'), 'setupMobileDrawer must implement toggleDrawer');
    assert.ok(mainJs.includes('translate-x-full') && mainJs.includes('translate-x-0'), 'Must toggle translate-x-full and translate-x-0');
  });
});
