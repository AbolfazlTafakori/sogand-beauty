import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

describe('Modern Bottom Mobile Navigation Bar (Dock) Suite', () => {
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

  test('Public Pages Count: Exactly 26 public pages have Bottom Mobile Dock', () => {
    assert.strictEqual(publicFiles.length, 26, 'Should have exactly 26 public pages');
  });

  publicFiles.forEach(file => {
    test(`Bottom Dock Structure in: ${file}`, () => {
      const content = fs.readFileSync(path.join(frontendDir, file), 'utf-8');

      // 1. Bottom Dock Container
      assert.ok(content.includes('id="mobileBottomNav"'), `${file} must contain #mobileBottomNav`);
      assert.ok(content.includes('fixed bottom-0 inset-x-0 z-50 bg-white/95 backdrop-blur-md border-t border-[#f5c2da]/80 shadow-2xl px-2 py-2 flex items-center justify-around md:hidden'), `${file} must have mobile dock classes`);

      // 2. Body responsive padding
      assert.ok(content.includes('pb-20 md:pb-0'), `${file} body must contain pb-20 md:pb-0 to avoid dock overlap`);

      // 3. Exactly 5 core navigation items
      assert.ok(content.includes('data-nav-item="home"'), `${file} must contain home nav item`);
      assert.ok(content.includes('data-nav-item="shop"'), `${file} must contain shop nav item`);
      assert.ok(content.includes('data-nav-item="booking"'), `${file} must contain central booking nav item`);
      assert.ok(content.includes('data-nav-item="academy"'), `${file} must contain academy nav item`);
      assert.ok(content.includes('data-nav-item="profile"'), `${file} must contain profile nav item`);

      // 4. Central button styling (Elevated gradient floating action button)
      assert.ok(
        content.includes('w-12 h-12') &&
        content.includes('bg-gradient-to-tr from-[#d23284] to-[#f5c2da]') &&
        content.includes('border-4 border-white'),
        `${file} central button must have elevated floating action styling with gradient and 4px white border`
      );
      assert.ok(content.includes('href="booking.html"'), `${file} booking button must link to booking.html`);
    });
  });

  test('Active states accurately marked per page', () => {
    const indexContent = fs.readFileSync(path.join(frontendDir, 'index.html'), 'utf-8');
    assert.ok(indexContent.includes('data-nav-item="home" class="flex-1 flex flex-col items-center justify-center text-[#d23284] font-extrabold scale-105'));

    const shopContent = fs.readFileSync(path.join(frontendDir, 'shop.html'), 'utf-8');
    assert.ok(shopContent.includes('data-nav-item="shop" class="flex-1 flex flex-col items-center justify-center text-[#d23284] font-extrabold scale-105'));

    const coursesContent = fs.readFileSync(path.join(frontendDir, 'courses.html'), 'utf-8');
    assert.ok(coursesContent.includes('data-nav-item="academy" class="flex-1 flex flex-col items-center justify-center text-[#d23284] font-extrabold scale-105'));

    const userDashContent = fs.readFileSync(path.join(frontendDir, 'user-dashboard.html'), 'utf-8');
    assert.ok(userDashContent.includes('data-nav-item="profile" class="flex-1 flex flex-col items-center justify-center text-[#d23284] font-extrabold scale-105'));
  });

  test('Mobile Header Cleanliness: Duplicate cart and user icons are hidden on mobile (< 768px)', () => {
    publicFiles.forEach(file => {
      const content = fs.readFileSync(path.join(frontendDir, file), 'utf-8');
      const headerMatch = content.match(/<header[^>]*>[\s\S]*?<\/header>/);
      assert.ok(headerMatch, `${file} must contain header`);
      const headerContent = headerMatch[0];

      // Cart link in header must be hidden on mobile (hidden md:inline-flex)
      assert.ok(
        headerContent.includes('href="cart.html"') && headerContent.includes('hidden md:inline-flex'),
        `${file} header cart button must be hidden on mobile via hidden md:inline-flex`
      );

      // User account link in header must be hidden on mobile (hidden md:inline-flex)
      assert.ok(
        headerContent.includes('href="user-dashboard.html"') && headerContent.includes('hidden md:inline-flex'),
        `${file} header user dashboard button must be hidden on mobile via hidden md:inline-flex`
      );
    });
  });

  test('main.js includes setupBottomNav() with typography updates', () => {
    const mainJs = fs.readFileSync(path.join(frontendDir, 'src/js/main.js'), 'utf-8');
    assert.ok(mainJs.includes('export function setupBottomNav()'), 'main.js must export setupBottomNav');
    assert.ok(mainJs.includes('setupBottomNav();'), 'main.js init must call setupBottomNav');
    assert.ok(mainJs.includes('window.setupBottomNav = setupBottomNav;'), 'main.js must attach to window');
  });
});
