import { test, describe } from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

describe('Comprehensive Responsive Rebuild & Viewport Suite', () => {
  const frontendDir = path.resolve(fileURLToPath(new URL('../../', import.meta.url)));
  const allHtmlFiles = fs.readdirSync(frontendDir).filter(f => f.endsWith('.html'));

  test('Page Count: All 42 production HTML pages exist', () => {
    assert.strictEqual(allHtmlFiles.length, 42, `Expected 42 pages, found ${allHtmlFiles.length}`);
  });

  test('Zero Horizontal Overflow: All 42 HTML pages have overflow-x-hidden on <body>', () => {
    allHtmlFiles.forEach(file => {
      const content = fs.readFileSync(path.join(frontendDir, file), 'utf-8');
      const bodyMatch = content.match(/<body[^>]*>/);
      assert.ok(bodyMatch, `${file} must contain <body> tag`);
      assert.ok(
        bodyMatch[0].includes('overflow-x-hidden'),
        `${file} <body> must contain overflow-x-hidden class`
      );
    });
  });

  test('Global CSS Theme: Includes responsive touch targets, table scroll, and font rules', () => {
    const cssPath = path.join(frontendDir, 'src/css/theme.css');
    const cssContent = fs.readFileSync(cssPath, 'utf-8');

    // Font enforcement
    assert.ok(cssContent.includes("'Vazirmatn'"), 'theme.css must enforce Vazirmatn font');

    // Viewport overflow-x protection
    assert.ok(cssContent.includes('overflow-x: hidden'), 'theme.css must enforce global overflow-x: hidden');

    // Smooth data table scrolling
    assert.ok(cssContent.includes('.overflow-x-auto'), 'theme.css must style .overflow-x-auto');
    assert.ok(cssContent.includes('-webkit-overflow-scrolling: touch'), 'theme.css must support touch momentum scrolling');

    // Mobile touch target standards (44px)
    assert.ok(cssContent.includes('min-height: 44px;'), 'theme.css must enforce 44px min-height for touch targets');

    // Number & currency wrapping prevention
    assert.ok(cssContent.includes('.price-val'), 'theme.css must style .price-val');
    assert.ok(cssContent.includes('font-variant-numeric: tabular-nums'), 'theme.css must format numbers with tabular-nums');
  });

  test('Priority Grid Collapsing: Multi-column grids stack on mobile (<640px)', () => {
    // 1. index.html Trust KPIs
    const indexContent = fs.readFileSync(path.join(frontendDir, 'index.html'), 'utf-8');
    assert.ok(
      indexContent.includes('grid grid-cols-1 sm:grid-cols-3 gap-4 pt-4 border-t border-slate-100 w-full'),
      'index.html KPIs must stack with grid-cols-1 on mobile'
    );

    // 2. courses.html Stats
    const coursesContent = fs.readFileSync(path.join(frontendDir, 'courses.html'), 'utf-8');
    assert.ok(
      coursesContent.includes('grid grid-cols-1 sm:grid-cols-3 gap-4 pt-3 text-right'),
      'courses.html stats must stack with grid-cols-1 on mobile'
    );

    // 3. admin-quick-booking.html booking sources
    const qbContent = fs.readFileSync(path.join(frontendDir, 'admin-quick-booking.html'), 'utf-8');
    assert.ok(
      qbContent.includes('grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-2.5'),
      'admin-quick-booking.html booking sources must stack on mobile'
    );

    // 4. academy-exam.html question map
    const examContent = fs.readFileSync(path.join(frontendDir, 'academy-exam.html'), 'utf-8');
    assert.ok(
      examContent.includes('grid grid-cols-4 sm:grid-cols-5 gap-1.5 text-center text-xs'),
      'academy-exam.html question map must adapt to mobile viewports'
    );

    // 5. booking.html master/service options
    const bookingContent = fs.readFileSync(path.join(frontendDir, 'booking.html'), 'utf-8');
    assert.ok(
      bookingContent.includes('grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3'),
      'booking.html options grid must collapse to grid-cols-1 on mobile'
    );

    // 6. user-dashboard.html stats summary
    const dashContent = fs.readFileSync(path.join(frontendDir, 'user-dashboard.html'), 'utf-8');
    assert.ok(
      dashContent.includes('grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 py-3 border-y border-dashed border-slate-200 text-xs'),
      'user-dashboard.html summary grid must collapse on mobile'
    );
  });

  test('Responsive Modals: Render as bottom sheets on mobile viewports', () => {
    const modalFiles = [
      'admin-orders.html', 'admin-calendar.html', 'admin-reception.html',
      'vip-club.html', 'inventory.html', 'staff-portal.html', 'booking.html'
    ];

    modalFiles.forEach(file => {
      const content = fs.readFileSync(path.join(frontendDir, file), 'utf-8');
      
      // Outer modal container has items-end sm:items-center & p-0 sm:p-4
      assert.ok(
        content.includes('items-end sm:items-center') && content.includes('p-0 sm:p-4'),
        `${file} modal container must have items-end sm:items-center and p-0 sm:p-4`
      );

      // Inner card has rounded-t-3xl sm:rounded-2xl and max-h-[90vh] overflow-y-auto
      assert.ok(
        content.includes('rounded-t-3xl sm:rounded-2xl'),
        `${file} modal inner card must have rounded-t-3xl sm:rounded-2xl for mobile bottom sheet`
      );
      assert.ok(
        content.includes('max-h-[90vh] overflow-y-auto'),
        `${file} modal inner card must have max-h-[90vh] overflow-y-auto to prevent mobile cutoff`
      );
    });
  });

  test('Data Tables: Horizontally swipeable with min-w-[700px] and overflow-x-auto wrapper', () => {
    const tableFiles = [
      'admin-orders.html', 'admin-calendar.html', 'admin-reception.html',
      'inventory.html', 'inventory-advanced.html', 'staff-commission.html', 'staff-portal.html'
    ];

    tableFiles.forEach(file => {
      const content = fs.readFileSync(path.join(frontendDir, file), 'utf-8');
      assert.ok(content.includes('overflow-x-auto'), `${file} must wrap table in overflow-x-auto`);
      assert.ok(
        content.includes('min-w-[700px]') || content.includes('min-w-[650px]'),
        `${file} table must enforce minimum readable width on mobile`
      );
    });
  });
});
