import { after, before, describe, it } from 'node:test';
import assert from 'node:assert/strict';
import type { FastifyInstance } from 'fastify';
import { buildApp } from '../src/app.js';
import { getJwtSecret } from '../src/lib/auth.js';
import { prisma } from '../src/lib/prisma.js';

let app: FastifyInstance;
let ownerToken = '';
let stylistToken = '';

describe('Sogand Salon & Academy — Backend API Integration Suite', () => {
  before(async () => {
    process.env.NODE_ENV = 'test';
    app = await buildApp();
    await app.ready();

    // Authenticate OWNER & STYLIST tokens once for RBAC and protected routes
    const ownerRes = await app.inject({
      method: 'POST',
      url: '/api/v1/auth/admin/login',
      payload: { username: 'director.sogand', password: 'Sogand@1403' }
    });
    assert.equal(ownerRes.statusCode, 200);
    const ownerBody = ownerRes.json();
    assert.equal(ownerBody.ok, true);
    assert.equal(ownerBody.data.staff.role, 'OWNER');
    assert.ok(ownerBody.data.token);
    ownerToken = ownerBody.data.token;

    const stylistRes = await app.inject({
      method: 'POST',
      url: '/api/v1/auth/admin/login',
      payload: { username: 'master.radfar', password: 'Sogand@1403' }
    });
    assert.equal(stylistRes.statusCode, 200);
    const stylistBody = stylistRes.json();
    assert.equal(stylistBody.ok, true);
    assert.equal(stylistBody.data.staff.role, 'STYLIST');
    assert.ok(stylistBody.data.token);
    stylistToken = stylistBody.data.token;
  });

  after(async () => {
    await app.close();
    await prisma.$disconnect();
  });

  it('GET /api/v1/health returns 200 with healthy PostgreSQL connection', async () => {
    const res = await app.inject({ method: 'GET', url: '/api/v1/health' });
    assert.equal(res.statusCode, 200);
    const body = res.json();
    assert.equal(body.ok, true);
    assert.equal(body.data.status, 'healthy');
    assert.equal(body.data.database, 'connected');
    assert.equal(typeof body.data.demoMode, 'boolean');
    assert.ok(res.headers['content-security-policy']);
    assert.equal(res.headers['x-content-type-options'], 'nosniff');
    assert.equal(res.headers['x-frame-options'], 'DENY');
  });

  it('Enforces RBAC and Super Admin deactivation protection', async () => {
    // 1. Unauthenticated request is rejected with 401
    const unauth = await app.inject({ method: 'GET', url: '/api/v1/staff/accounts' });
    assert.equal(unauth.statusCode, 401);

    // 2. STYLIST lacks `roles` and `cms` permissions -> 403 Forbidden
    const stylistRoles = await app.inject({
      method: 'GET',
      url: '/api/v1/staff/accounts',
      headers: { authorization: `Bearer ${stylistToken}` }
    });
    assert.equal(stylistRoles.statusCode, 403);

    const stylistCms = await app.inject({
      method: 'PUT',
      url: '/api/v1/cms/config',
      headers: { authorization: `Bearer ${stylistToken}` },
      payload: { test: true }
    });
    assert.equal(stylistCms.statusCode, 403);

    // 3. OWNER can list staff accounts
    const ownerRoles = await app.inject({
      method: 'GET',
      url: '/api/v1/staff/accounts',
      headers: { authorization: `Bearer ${ownerToken}` }
    });
    assert.equal(ownerRoles.statusCode, 200);
    const accounts = ownerRoles.json().data as Array<{ staffCode: string; isProtected: boolean }>;
    assert.ok(accounts.some((a) => a.staffCode === 'ADMIN-001' && a.isProtected));

    // 4. Attempting to deactivate or demote protected Super Admin ADMIN-001 -> 403 PROTECTED_SUPER_ADMIN
    const deactivateRes = await app.inject({
      method: 'PATCH',
      url: '/api/v1/staff/accounts/ADMIN-001',
      headers: { authorization: `Bearer ${ownerToken}` },
      payload: { isActive: false }
    });
    assert.equal(deactivateRes.statusCode, 403);
    assert.equal(deactivateRes.json().error.code, 'PROTECTED_SUPER_ADMIN');
  });

  it('Customer OTP login flow requests devOtp and issues valid customer JWT', async () => {
    const mobile = '09121112233';
    const reqRes = await app.inject({
      method: 'POST',
      url: '/api/v1/auth/otp/request',
      payload: { mobile }
    });
    assert.equal(reqRes.statusCode, 200);
    const devOtp = reqRes.json().data.devOtp as string;
    assert.match(devOtp, /^\d{5}$/);

    try {
      const verifyRes = await app.inject({
        method: 'POST',
        url: '/api/v1/auth/otp/verify',
        payload: { mobile, code: devOtp }
      });
      assert.equal(verifyRes.statusCode, 200);
      const vBody = verifyRes.json();
      assert.equal(vBody.ok, true);
      assert.ok(vBody.data.token);
      assert.equal(vBody.data.user.mobile, mobile);
    } finally {
      await prisma.otpCode.deleteMany({ where: { mobile } });
    }
  });

  it('PUT /api/v1/cms/config persists CMS changes to PostgreSQL and restores cleanly', async () => {
    const initialRes = await app.inject({ method: 'GET', url: '/api/v1/cms/config' });
    assert.equal(initialRes.statusCode, 200);
    const originalBrand = initialRes.json().data.brand as Record<string, unknown>;

    try {
      const updatedTitle = 'سالن و آکادمی سوگند — تست یکپارچه';
      const putRes = await app.inject({
        method: 'PUT',
        url: '/api/v1/cms/config',
        headers: { authorization: `Bearer ${ownerToken}` },
        payload: { brand: { ...originalBrand, siteName: updatedTitle } }
      });
      assert.equal(putRes.statusCode, 200);

      const refetchRes = await app.inject({ method: 'GET', url: '/api/v1/cms/config' });
      assert.equal(refetchRes.statusCode, 200);
      assert.equal(refetchRes.json().data.brand.siteName, updatedTitle);
    } finally {
      await app.inject({
        method: 'PUT',
        url: '/api/v1/cms/config',
        headers: { authorization: `Bearer ${ownerToken}` },
        payload: { brand: originalBrand }
      });
    }
  });

  it('Appointment creation prevents double-booking same staff/date/slot (409 SLOT_CONFLICT)', async () => {
    const payload = {
      clientName: 'مشتری تست رزرو',
      clientPhone: '09121234567',
      staffName: 'نگار رادفر',
      serviceTitle: 'کراتین ابریشمی نانو',
      dateShamsi: '1403/09/25',
      timeSlot: '15:30',
      durationMinutes: 120,
      totalPrice: 4200000,
      depositAmount: 1050000,
      channel: 'ONLINE'
    };

    let createdId = '';
    try {
      const first = await app.inject({
        method: 'POST',
        url: '/api/v1/appointments',
        payload
      });
      assert.equal(first.statusCode, 201);
      createdId = first.json().data.id;

      const conflict = await app.inject({
        method: 'POST',
        url: '/api/v1/appointments',
        payload
      });
      assert.equal(conflict.statusCode, 409);
      assert.equal(conflict.json().error.code, 'SLOT_CONFLICT');
    } finally {
      if (createdId) {
        await prisma.appointment.delete({ where: { id: createdId } }).catch(() => {});
      }
    }
  });

  it('Orders list returns exact 42 seeded counts and checkout enforces server-side pricing, promo, points & stock decrement', async () => {
    const listRes = await app.inject({
      method: 'GET',
      url: '/api/v1/orders',
      headers: { authorization: `Bearer ${ownerToken}` }
    });
    assert.equal(listRes.statusCode, 200);
    const listData = listRes.json().data;
    assert.equal(listData.counts.all, 42);
    assert.equal(listData.counts.PENDING, 6);
    assert.equal(listData.counts.SHIPPED, 28);
    assert.equal(listData.counts.DELIVERED, 5);
    assert.equal(listData.counts.RETURNED, 3);

    const beforeProduct = await prisma.product.findUniqueOrThrow({ where: { sku: 'OLX-N3-100' } });
    const beforeUser = await prisma.user.findUniqueOrThrow({ where: { mobile: '09121112233' } });
    const beforePromo = await prisma.promoCode.findUniqueOrThrow({ where: { code: 'HOMECARE10' } });

    let createdOrderId = '';
    try {
      const checkoutRes = await app.inject({
        method: 'POST',
        url: '/api/v1/orders/checkout',
        payload: {
          customerName: 'سحر رادمنش',
          customerPhone: '09121112233',
          shippingAddress: 'تهران، فرشته، پلاک ۱۰',
          shippingMethod: 'COURIER',
          promoCode: 'HOMECARE10',
          usePoints: true,
          paymentMethod: 'ONLINE',
          items: [{ sku: 'OLX-N3-100', itemType: 'PRODUCT', quantity: 1 }]
        }
      });

      assert.equal(checkoutRes.statusCode, 201);
      const { order, breakdown } = checkoutRes.json().data;
      createdOrderId = order.id;

      // 1,380,000 subtotal - 10% (138,000) - 650 points (65,000) = 1,177,000
      assert.equal(breakdown.subtotal, 1380000);
      assert.equal(breakdown.discountAmount, 138000);
      assert.equal(breakdown.appliedPromoCode, 'HOMECARE10');
      assert.equal(breakdown.pointsRedeemed, 650);
      assert.equal(breakdown.pointsDiscount, 65000);
      assert.equal(breakdown.totalAmount, 1177000);
      assert.equal(order.totalAmount, 1177000);

      const afterProduct = await prisma.product.findUniqueOrThrow({ where: { sku: 'OLX-N3-100' } });
      assert.equal(afterProduct.stockQty, beforeProduct.stockQty - 1);
    } finally {
      if (createdOrderId) {
        await prisma.order.delete({ where: { id: createdOrderId } }).catch(() => {});
      }
      await prisma.product.update({
        where: { id: beforeProduct.id },
        data: { stockQty: beforeProduct.stockQty }
      });
      await prisma.user.update({
        where: { id: beforeUser.id },
        data: { loyaltyPoints: beforeUser.loyaltyPoints }
      });
      await prisma.promoCode.update({
        where: { id: beforePromo.id },
        data: { usedCount: beforePromo.usedCount }
      });
    }
  });

  it('Staff commissions API and Paya CSV match exact server math (199,400,000 gross / 17,060,000 Aida)', async () => {
    const commRes = await app.inject({
      method: 'GET',
      url: '/api/v1/staff/commissions',
      headers: { authorization: `Bearer ${ownerToken}` }
    });
    assert.equal(commRes.statusCode, 200);
    const { records, summary } = commRes.json().data;
    assert.equal(summary.totalGross, 199400000);
    assert.equal(summary.totalNet, 67180000);
    assert.equal(summary.pendingCommission, 22060000);

    const aida = (records as Array<{ computedNet: number; staff: { fullName: string } }>).find(
      (r) => r.staff.fullName === 'آیدا مقدم'
    );
    assert.ok(aida);
    assert.equal(aida.computedNet, 17060000);

    const csvRes = await app.inject({
      method: 'GET',
      url: '/api/v1/staff/commissions/paya.csv',
      headers: { authorization: `Bearer ${ownerToken}` }
    });
    assert.equal(csvRes.statusCode, 200);
    assert.ok(csvRes.body.includes('آیدا مقدم'));
    assert.ok(csvRes.body.includes('17060000'));
  });

  it('POS transaction creation and Inventory SKU stock entry persist transactionally', async () => {
    let posId = '';
    const beforeProd = await prisma.product.findUniqueOrThrow({ where: { sku: 'KPRO-COL-500' } });
    let entryId = '';

    try {
      const posRes = await app.inject({
        method: 'POST',
        url: '/api/v1/pos/transactions',
        headers: { authorization: `Bearer ${ownerToken}` },
        payload: {
          clientName: 'سحر رادمنش',
          items: [{ sku: 'SRV-101', title: 'کراتین ابریشمی نانو', quantity: 1, unitPrice: 4200000, artist: 'نگار رادفر' }],
          discountPercent: 10,
          paymentMethod: 'POS_SAMAN'
        }
      });
      assert.equal(posRes.statusCode, 201);
      const posData = posRes.json().data;
      posId = posData.id;
      assert.match(posData.invoiceNumber, /^INV-\d+$/);
      assert.equal(posData.subtotal, 4200000);
      assert.equal(posData.discountAmount, 420000);
      assert.equal(posData.totalPaid, 3780000);

      const invRes = await app.inject({
        method: 'POST',
        url: '/api/v1/inventory/entries',
        headers: { authorization: `Bearer ${ownerToken}` },
        payload: {
          sku: 'KPRO-COL-500',
          supplier: 'تامین‌کننده رسمی تست',
          invoiceNumber: 'FAC-TEST-991',
          invoiceDate: '1403/02/25',
          quantityAdded: 5,
          minAlarmQty: beforeProd.minAlarmQty,
          unitPrice: beforeProd.unitCost
        }
      });
      assert.equal(invRes.statusCode, 201);
      const invData = invRes.json().data;
      entryId = invData.entry.id;
      assert.equal(invData.product.stockQty, beforeProd.stockQty + 5);
    } finally {
      if (posId) {
        await prisma.posTransaction.delete({ where: { id: posId } }).catch(() => {});
      }
      if (entryId) {
        await prisma.inventoryEntry.delete({ where: { id: entryId } }).catch(() => {});
      }
      await prisma.product.update({
        where: { id: beforeProd.id },
        data: {
          stockQty: beforeProd.stockQty,
          unitCost: beforeProd.unitCost,
          minAlarmQty: beforeProd.minAlarmQty
        }
      });
    }
  });

  it('Workshop booking locks seats against double booking (409 SEAT_ALREADY_BOOKED) and verifies QAL certificate', async () => {
    let createdBookingId = '';
    try {
      // Seeded A4 seat is already booked -> 409
      const seededConflict = await app.inject({
        method: 'POST',
        url: '/api/v1/academy/workshops/bookings',
        payload: {
          sessionKey: 'default',
          seatCode: 'A4',
          studentName: 'هنرجوی تست',
          studentPhone: '09123334455',
          nationalId: '0011223344',
          paymentType: 'DEPOSIT'
        }
      });
      assert.equal(seededConflict.statusCode, 409);
      assert.equal(seededConflict.json().error.code, 'SEAT_ALREADY_BOOKED');

      // Book a fresh test seat (C9) -> 201, then duplicate retry -> 409
      const freeRes = await app.inject({
        method: 'POST',
        url: '/api/v1/academy/workshops/bookings',
        payload: {
          sessionKey: 'default',
          seatCode: 'C9',
          studentName: 'المیرا حسینی',
          studentPhone: '09129876543',
          nationalId: '0088776655',
          paymentType: 'FULL'
        }
      });
      assert.equal(freeRes.statusCode, 201);
      createdBookingId = freeRes.json().data.id;

      const dupRes = await app.inject({
        method: 'POST',
        url: '/api/v1/academy/workshops/bookings',
        payload: {
          sessionKey: 'default',
          seatCode: 'C9',
          studentName: 'شخص دوم',
          studentPhone: '09129876544',
          nationalId: '0088776644',
          paymentType: 'DEPOSIT'
        }
      });
      assert.equal(dupRes.statusCode, 409);
      assert.equal(dupRes.json().error.code, 'SEAT_ALREADY_BOOKED');

      // QAL Certificate verification
      const certRes = await app.inject({
        method: 'GET',
        url: '/api/v1/academy/certificates/QAL-UK-884291'
      });
      assert.equal(certRes.statusCode, 200);
      assert.equal(certRes.json().data.serial, 'QAL-UK-884291');
      assert.equal(certRes.json().data.studentNameEn, 'Sara Mohammadi');
    } finally {
      if (createdBookingId) {
        await prisma.workshopBooking.delete({ where: { id: createdBookingId } }).catch(() => {});
      }
    }
  });

  it('Enforces production JWT_SECRET guard, omits devOtp in prod, maps malformed FK/missing IDs to 404 (not 500), and rotates staff password', async () => {
    const prevNodeEnv = process.env.NODE_ENV;
    const prevJwt = process.env.JWT_SECRET;
    try {
      // 1. Production JWT_SECRET guard
      process.env.NODE_ENV = 'production';
      process.env.JWT_SECRET = 'short_secret';
      assert.throws(() => getJwtSecret(), /JWT_SECRET must be set/i);

      process.env.JWT_SECRET = 'sogand_gloss_dream_dev_jwt_secret_key_change_in_production_2026';
      assert.throws(() => getJwtSecret(), /JWT_SECRET must be set/i);

      process.env.JWT_SECRET = 'a9f8b7c6d5e4f3a2b1c0d9e8f7a6b5c4d3e2f1a0b9c8d7e6f5a4b3c2d1e0f9a8';
      assert.equal(getJwtSecret().length, 64);

      // 2. devOtp omitted in production mode
      const prodOtpRes = await app.inject({
        method: 'POST',
        url: '/api/v1/auth/otp/request',
        payload: { mobile: '09121112299' }
      });
      assert.equal(prodOtpRes.statusCode, 200);
      assert.equal(prodOtpRes.json().data.devOtp, undefined);
    } finally {
      process.env.NODE_ENV = prevNodeEnv;
      if (prevJwt === undefined) delete process.env.JWT_SECRET;
      else process.env.JWT_SECRET = prevJwt;
      await prisma.otpCode.deleteMany({ where: { mobile: '09121112299' } }).catch(() => {});
    }

    // 3. Invalid foreign IDs return 404 JSON instead of 500
    const badPosRes = await app.inject({
      method: 'POST',
      url: '/api/v1/pos/transactions',
      headers: { authorization: `Bearer ${ownerToken}` },
      payload: {
        clientId: 'nonexistent-client-id-1234',
        clientName: 'تست خطا',
        items: [{ title: 'تست', quantity: 1, unitPrice: 100000 }],
        paymentMethod: 'CASH'
      }
    });
    assert.equal(badPosRes.statusCode, 404);
    assert.equal(badPosRes.json().error.code, 'CLIENT_NOT_FOUND');

    const badShiftRes = await app.inject({
      method: 'PUT',
      url: '/api/v1/staff/shifts',
      headers: { authorization: `Bearer ${ownerToken}` },
      payload: {
        staffId: 'nonexistent-staff-id-1234',
        days: ['SAT'],
        shiftLabel: '۱۰ تا ۱۸'
      }
    });
    assert.equal(badShiftRes.statusCode, 404);
    assert.equal(badShiftRes.json().error.code, 'STAFF_NOT_FOUND');

    // 4. Staff password change endpoint round-trip (restore back to Sogand@1403 in finally)
    try {
      const chgRes = await app.inject({
        method: 'POST',
        url: '/api/v1/auth/admin/change-password',
        headers: { authorization: `Bearer ${stylistToken}` },
        payload: { currentPassword: 'Sogand@1403', newPassword: 'NewStrongPass#2026' }
      });
      assert.equal(chgRes.statusCode, 200);

      const loginNewRes = await app.inject({
        method: 'POST',
        url: '/api/v1/auth/admin/login',
        payload: { username: 'master.radfar', password: 'NewStrongPass#2026' }
      });
      assert.equal(loginNewRes.statusCode, 200);
      const newToken = loginNewRes.json().data.token;

      // Restore original dev password
      const restoreRes = await app.inject({
        method: 'POST',
        url: '/api/v1/auth/admin/change-password',
        headers: { authorization: `Bearer ${newToken}` },
        payload: { currentPassword: 'NewStrongPass#2026', newPassword: 'Sogand@1403' }
      });
      assert.equal(restoreRes.statusCode, 200);
    } catch (err) {
      // Best-effort safeguard if interrupted mid-test
      throw err;
    }
  });
});
