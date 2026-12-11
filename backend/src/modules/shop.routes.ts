import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { AppError } from '../lib/errors.js';
import { generateRrn, generateTrackingCode, normalizeIranianMobile } from '../lib/auth.js';
import { computeCheckoutTotals } from '../lib/finance.js';
import { csvRow } from '../lib/csv.js';
import { withCodeRetry } from '../lib/codes.js';
import { PaymentService, resolveAppBaseUrl } from '../lib/payments/payment.service.js';
import { requirePermission } from '../lib/rbac.js';
import { SmsService } from '../lib/sms/sms.service.js';

const checkoutSchema = z.object({
  customerName: z.string().min(2),
  customerPhone: z.string().min(10),
  shippingAddress: z.string().min(5),
  shippingMethod: z.enum(['COURIER', 'TIPAX', 'POST']).default('COURIER'),
  promoCode: z.string().optional().nullable(),
  usePoints: z.boolean().default(false),
  paymentMethod: z.enum(['ONLINE', 'CARD_TO_CARD', 'COD']).default('ONLINE'),
  paymentMode: z.enum(['GATEWAY', 'DIRECT']).default('DIRECT'),
  initiatePayment: z.boolean().optional(),
  items: z.array(
    z.object({
      productId: z.string().optional(),
      sku: z.string().optional(),
      slug: z.string().optional(),
      itemType: z.enum(['PRODUCT', 'SERVICE', 'COURSE']).default('PRODUCT'),
      quantity: z.number().int().min(1).max(99).default(1)
    })
  ).min(1, 'سبد خرید نمی‌تواند خالی باشد')
});

const adminOrderSchema = z.object({
  customerName: z.string().min(2),
  customerPhone: z.string().min(10),
  shippingAddress: z.string().min(5),
  shippingMethod: z.enum(['COURIER', 'TIPAX', 'POST']).default('COURIER'),
  productId: z.string(),
  quantity: z.number().int().min(1).max(99).default(1),
  paymentStatus: z.enum(['PENDING', 'PAID', 'CARD_TO_CARD', 'COD']).default('PAID')
});

export async function shopRoutes(app: FastifyInstance): Promise<void> {
  app.get('/api/v1/products', async (request) => {
    const q = z.object({
      category: z.string().optional(),
      brand: z.string().optional(),
      search: z.string().optional(),
      homecareOnly: z.string().optional()
    }).parse(request.query);

    const where: Record<string, unknown> = { isActive: true };
    if (q.category && q.category !== 'all') where.category = q.category;
    if (q.brand) where.brand = q.brand;
    if (q.homecareOnly === 'true') where.isHomecare = true;
    if (q.search) {
      where.OR = [
        { title: { contains: q.search, mode: 'insensitive' } },
        { brand: { contains: q.search, mode: 'insensitive' } },
        { sku: { contains: q.search, mode: 'insensitive' } }
      ];
    }

    const products = await prisma.product.findMany({ where, orderBy: { createdAt: 'asc' } });
    return { ok: true, data: products };
  });

  app.get('/api/v1/products/:id', async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const product = await prisma.product.findFirst({
      where: { OR: [{ id }, { sku: id }, { slug: id }] }
    });
    if (!product) throw new AppError(404, 'PRODUCT_NOT_FOUND', 'محصول مورد نظر یافت نشد.');
    return { ok: true, data: product };
  });

  app.post('/api/v1/orders/checkout', async (request, reply) => {
    const body = checkoutSchema.parse(request.body);
    const phone = normalizeIranianMobile(body.customerPhone);
    const useGateway = (body.paymentMode === 'GATEWAY' || body.initiatePayment === true) && body.paymentMethod === 'ONLINE';

    const result = await withCodeRetry(() => prisma.$transaction(async (tx) => {
      const resolvedItems: Array<{
        productId: string | null;
        itemType: 'PRODUCT' | 'SERVICE' | 'COURSE';
        title: string;
        quantity: number;
        unitPrice: number;
      }> = [];

      for (const reqItem of body.items) {
        if (reqItem.itemType === 'SERVICE') {
          const srv = await tx.service.findFirst({
            where: { OR: [{ id: reqItem.productId || '' }, { slug: reqItem.slug || '' }, { code: reqItem.sku || '' }] }
          });
          if (!srv) throw new AppError(404, 'SERVICE_NOT_FOUND', 'خدمت انتخاب‌شده یافت نشد.');
          resolvedItems.push({
            productId: null,
            itemType: 'SERVICE',
            title: srv.title,
            quantity: reqItem.quantity,
            unitPrice: Math.round(srv.basePrice * (srv.depositPercent / 100))
          });
        } else {
          const prod = await tx.product.findFirst({
            where: {
              OR: [
                ...(reqItem.productId ? [{ id: reqItem.productId }] : []),
                ...(reqItem.sku ? [{ sku: reqItem.sku }] : []),
                ...(reqItem.slug ? [{ slug: reqItem.slug }] : [])
              ]
            }
          });
          if (!prod || !prod.isActive) {
            throw new AppError(404, 'PRODUCT_NOT_FOUND', 'یکی از محصولات سبد خرید یافت نشد یا ناموجود است.');
          }
          if (useGateway) {
            if (prod.stockQty < reqItem.quantity) {
              throw new AppError(409, 'INSUFFICIENT_STOCK', `موجودی محصول «${prod.title}» کافی نیست (موجودی فعلی: ${prod.stockQty}).`);
            }
          } else {
            const decremented = await tx.product.updateMany({
              where: { id: prod.id, stockQty: { gte: reqItem.quantity } },
              data: { stockQty: { decrement: reqItem.quantity } }
            });
            if (decremented.count === 0) {
              throw new AppError(409, 'INSUFFICIENT_STOCK', `موجودی محصول «${prod.title}» کافی نیست (موجودی فعلی: ${prod.stockQty}).`);
            }
          }
          resolvedItems.push({
            productId: prod.id,
            itemType: 'PRODUCT',
            title: prod.title,
            quantity: reqItem.quantity,
            unitPrice: prod.price
          });
        }
      }

      let user = await tx.user.findUnique({ where: { mobile: phone } });
      if (!user) {
        const count = await tx.user.count();
        user = await tx.user.create({
          data: {
            fullName: body.customerName.trim(),
            mobile: phone,
            crmCode: `#CRM-${1100 + count + 1}`,
            loyaltyPoints: 650
          }
        });
      }

      let promo = null;
      if (body.promoCode && body.promoCode.trim()) {
        promo = await tx.promoCode.findUnique({
          where: { code: body.promoCode.trim().toUpperCase() }
        });
      }

      const requestedPoints = body.usePoints ? Math.min(user.loyaltyPoints, 650) : 0;
      const breakdown = computeCheckoutTotals({
        items: resolvedItems,
        promo,
        redeemPointsCount: requestedPoints,
        availablePoints: user.loyaltyPoints,
        pointValueToman: 100
      });

      if (!useGateway) {
        if (promo && breakdown.appliedPromoCode) {
          const promoInc = await tx.promoCode.updateMany({
            where: {
              id: promo.id,
              OR: [{ maxUses: null }, { usedCount: { lt: promo.maxUses ?? 999999999 } }]
            },
            data: { usedCount: { increment: 1 } }
          });
          if (promoInc.count === 0) {
            throw new AppError(409, 'PROMO_LIMIT_REACHED', 'سقف استفاده از این کد تخفیف به پایان رسیده است.');
          }
        }

        if (breakdown.pointsRedeemed > 0) {
          const ptsDec = await tx.user.updateMany({
            where: { id: user.id, loyaltyPoints: { gte: breakdown.pointsRedeemed } },
            data: { loyaltyPoints: { decrement: breakdown.pointsRedeemed } }
          });
          if (ptsDec.count === 0) {
            throw new AppError(409, 'INSUFFICIENT_POINTS', 'موجودی امتیاز شکوفه برای کسر کافی نیست.');
          }
        }
      }

      const orderCount = await tx.order.count();
      const orderCode = `#ORD-${8500 + orderCount + 1}`;
      const rrn = useGateway ? null : generateRrn();

      const order = await tx.order.create({
        data: {
          orderCode,
          userId: user.id,
          customerName: body.customerName.trim(),
          customerPhone: phone,
          shippingAddress: body.shippingAddress.trim(),
          shippingMethod: body.shippingMethod,
          postalTrackingCode: generateTrackingCode('TRK'),
          subtotal: breakdown.subtotal,
          discountAmount: breakdown.discountAmount,
          pointsRedeemed: breakdown.pointsRedeemed,
          pointsDiscount: breakdown.pointsDiscount,
          totalAmount: breakdown.totalAmount,
          promoCode: breakdown.appliedPromoCode,
          paymentStatus: useGateway
            ? 'PENDING'
            : body.paymentMethod === 'COD'
              ? 'COD'
              : body.paymentMethod === 'CARD_TO_CARD'
                ? 'CARD_TO_CARD'
                : 'PAID',
          orderStatus: 'PENDING',
          rrn,
          items: { create: resolvedItems }
        },
        include: { items: true }
      });

      return { order, breakdown };
    }));

    if (useGateway) {
      const payment = await PaymentService.initiatePayment({
        targetType: 'ORDER',
        targetId: result.order.id,
        mobile: phone,
        baseUrl: resolveAppBaseUrl(request)
      });
      return reply.status(201).send({
        ok: true,
        data: {
          ...result,
          payment,
          gatewayUrl: payment.gatewayUrl,
          trackingCode: payment.trackingCode
        }
      });
    }

    return reply.status(201).send({ ok: true, data: result });
  });

  app.get('/api/v1/orders', { preHandler: [requirePermission('orders')] }, async (request) => {
    const q = z.object({
      status: z.enum(['all', 'PENDING', 'SHIPPED', 'DELIVERED', 'RETURNED']).default('all'),
      search: z.string().optional(),
      page: z.coerce.number().int().min(1).default(1),
      limit: z.coerce.number().int().min(1).max(100).default(25)
    }).parse(request.query);

    const where: Record<string, unknown> = {};
    if (q.status !== 'all') where.orderStatus = q.status;
    if (q.search) {
      where.OR = [
        { orderCode: { contains: q.search, mode: 'insensitive' } },
        { customerName: { contains: q.search, mode: 'insensitive' } },
        { customerPhone: { contains: q.search, mode: 'insensitive' } }
      ];
    }

    const [orders, totalFiltered, grouped] = await Promise.all([
      prisma.order.findMany({
        where,
        include: { items: true },
        orderBy: { createdAt: 'desc' },
        skip: (q.page - 1) * q.limit,
        take: q.limit
      }),
      prisma.order.count({ where }),
      prisma.order.groupBy({
        by: ['orderStatus'],
        _count: { _all: true }
      })
    ]);

    const counts: Record<string, number> = { all: 0, PENDING: 0, SHIPPED: 0, DELIVERED: 0, RETURNED: 0 };
    for (const g of grouped) {
      counts[g.orderStatus] = g._count._all;
      counts.all += g._count._all;
    }

    return {
      ok: true,
      data: {
        orders,
        counts,
        pagination: {
          page: q.page,
          limit: q.limit,
          totalItems: totalFiltered,
          totalPages: Math.max(1, Math.ceil(totalFiltered / q.limit))
        }
      }
    };
  });

  app.post('/api/v1/orders/admin', { preHandler: [requirePermission('orders')] }, async (request, reply) => {
    const body = adminOrderSchema.parse(request.body);
    const phone = normalizeIranianMobile(body.customerPhone);
    const prod = await prisma.product.findUnique({ where: { id: body.productId } });
    if (!prod) throw new AppError(404, 'PRODUCT_NOT_FOUND', 'محصول انتخاب‌شده یافت نشد.');

    const subtotal = prod.price * body.quantity;
    const count = await prisma.order.count();
    const order = await prisma.order.create({
      data: {
        orderCode: `#ORD-${8500 + count + 1}`,
        customerName: body.customerName.trim(),
        customerPhone: phone,
        shippingAddress: body.shippingAddress.trim(),
        shippingMethod: body.shippingMethod,
        subtotal,
        totalAmount: subtotal,
        paymentStatus: body.paymentStatus,
        orderStatus: 'PENDING',
        items: {
          create: [{
            productId: prod.id,
            itemType: 'PRODUCT',
            title: prod.title,
            quantity: body.quantity,
            unitPrice: prod.price
          }]
        }
      },
      include: { items: true }
    });

    return reply.status(201).send({ ok: true, data: order });
  });

  app.patch('/api/v1/orders/:id/status', { preHandler: [requirePermission('orders')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = z.object({
      orderStatus: z.enum(['PENDING', 'SHIPPED', 'DELIVERED', 'RETURNED']),
      postalTrackingCode: z.string().optional().nullable()
    }).parse(request.body);

    const updated = await prisma.order.update({
      where: { id },
      data: {
        orderStatus: body.orderStatus,
        ...(body.postalTrackingCode !== undefined ? { postalTrackingCode: body.postalTrackingCode } : {})
      },
      include: { items: true }
    });
    if (body.orderStatus === 'SHIPPED') {
      void SmsService.sendOrderShipped(updated.customerPhone, {
        orderCode: updated.orderCode,
        postalTrackingCode: updated.postalTrackingCode
      });
    }
    return { ok: true, data: updated };
  });

  app.get('/api/v1/orders/export.csv', { preHandler: [requirePermission('orders')] }, async (_request, reply) => {
    const orders = await prisma.order.findMany({ include: { items: true }, orderBy: { createdAt: 'desc' } });
    const headers = ['کد سفارش', 'نام مشتری', 'موبایل', 'وضعیت سفارش', 'مبلغ کل (تومان)', 'کد رهگیری', 'آدرس'];
    const lines = [csvRow(headers)];
    for (const o of orders) {
      lines.push(csvRow([
        o.orderCode,
        o.customerName,
        o.customerPhone,
        o.orderStatus,
        String(o.totalAmount),
        o.postalTrackingCode || '-',
        o.shippingAddress
      ]));
    }

    reply.header('Content-Type', 'text/csv; charset=utf-8');
    reply.header('Content-Disposition', 'attachment; filename="sogand_orders_export.csv"');
    return reply.send('\uFEFF' + lines.join('\r\n'));
  });
}
