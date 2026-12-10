import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { AppError } from '../lib/errors.js';
import { requirePermission } from '../lib/rbac.js';

const entrySchema = z.object({
  sku: z.string().min(2),
  title: z.string().min(2).optional(),
  category: z.string().default('مصرف سالنی'),
  brand: z.string().default('Sogand Pro'),
  volumeLabel: z.string().default('استاندارد'),
  supplier: z.string().min(2),
  invoiceNumber: z.string().min(2),
  invoiceDate: z.string().min(4),
  quantityAdded: z.number().int().min(1),
  minAlarmQty: z.number().int().min(1).default(4),
  unitPrice: z.number().int().min(0)
});

const itemPatchSchema = z.object({
  title: z.string().min(2).optional(),
  category: z.string().optional(),
  stockQty: z.number().int().min(0).optional(),
  minAlarmQty: z.number().int().min(1).optional(),
  unitCost: z.number().int().min(0).optional(),
  price: z.number().int().min(0).optional()
});

const poCreateSchema = z.object({
  productId: z.string().optional(),
  sku: z.string().optional(),
  supplier: z.string().min(2),
  requestedQty: z.number().int().min(1),
  notes: z.string().optional()
});

const weighingSchema = z.object({
  timeLabel: z.string().optional(),
  staffName: z.string().min(2),
  clientName: z.string().min(2),
  formula: z.string().min(2),
  netWeightGrams: z.number().positive(),
  residueLabel: z.string().default('۱.۵ گرم (عالی)'),
  efficiencyPercent: z.number().int().min(1).max(100).default(99)
});

export async function inventoryRoutes(app: FastifyInstance): Promise<void> {
  app.get('/api/v1/inventory/items', { preHandler: [requirePermission('inventory')] }, async () => {
    const [items, purchaseOrders] = await Promise.all([
      prisma.product.findMany({ orderBy: { createdAt: 'asc' } }),
      prisma.purchaseOrder.findMany({
        include: { product: { select: { sku: true, title: true } } },
        orderBy: { createdAt: 'desc' }
      })
    ]);

    const criticalLowStockCount = items.filter((i) => i.stockQty < i.minAlarmQty).length;
    const totalValuation = items.reduce((sum, i) => sum + i.stockQty * (i.unitCost || i.price), 0);
    const pendingOrdersCount = purchaseOrders.filter((p) => p.status === 'PENDING').length;

    return {
      ok: true,
      data: {
        items,
        purchaseOrders,
        kpis: {
          totalSkus: items.length,
          criticalLowStockCount,
          totalValuation,
          pendingOrdersCount
        }
      }
    };
  });

  app.patch('/api/v1/inventory/items/:id', { preHandler: [requirePermission('inventory')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = itemPatchSchema.parse(request.body);
    const existing = await prisma.product.findFirst({ where: { OR: [{ id }, { sku: id }] } });
    if (!existing) throw new AppError(404, 'PRODUCT_NOT_FOUND', 'کالای انبار یافت نشد.');

    const updated = await prisma.product.update({
      where: { id: existing.id },
      data: body
    });
    return { ok: true, data: updated };
  });

  app.post('/api/v1/inventory/entries', { preHandler: [requirePermission('inventory')] }, async (request, reply) => {
    const body = entrySchema.parse(request.body);
    const skuNorm = body.sku.trim().toUpperCase();

    const result = await prisma.$transaction(async (tx) => {
      let product = await tx.product.findUnique({ where: { sku: skuNorm } });
      if (product) {
        product = await tx.product.update({
          where: { id: product.id },
          data: {
            stockQty: { increment: body.quantityAdded },
            unitCost: body.unitPrice,
            minAlarmQty: body.minAlarmQty
          }
        });
      } else {
        if (!body.title) {
          throw new AppError(400, 'TITLE_REQUIRED', 'برای تعریف کالای جدید، وارد کردن نام کالا الزامی است.');
        }
        product = await tx.product.create({
          data: {
            sku: skuNorm,
            slug: skuNorm.toLowerCase().replace(/[^a-z0-9-]+/g, '-') + '-' + Date.now(),
            title: body.title,
            brand: body.brand,
            category: body.category,
            volumeLabel: body.volumeLabel,
            description: `ثبت‌شده از فاکتور ${body.invoiceNumber}`,
            price: body.unitPrice,
            unitCost: body.unitPrice,
            stockQty: body.quantityAdded,
            minAlarmQty: body.minAlarmQty,
            isHomecare: body.category === 'هوم‌کر'
          }
        });
      }

      const entry = await tx.inventoryEntry.create({
        data: {
          supplier: body.supplier,
          invoiceNumber: body.invoiceNumber,
          invoiceDate: body.invoiceDate,
          productId: product.id,
          quantityAdded: body.quantityAdded,
          unitPrice: body.unitPrice
        }
      });

      return { product, entry };
    });

    return reply.status(201).send({ ok: true, data: result });
  });

  app.get('/api/v1/inventory/purchase-orders', { preHandler: [requirePermission('inventory')] }, async () => {
    const orders = await prisma.purchaseOrder.findMany({
      include: { product: { select: { sku: true, title: true } } },
      orderBy: { createdAt: 'desc' }
    });
    return { ok: true, data: orders };
  });

  app.post('/api/v1/inventory/purchase-orders', { preHandler: [requirePermission('inventory')] }, async (request, reply) => {
    const body = poCreateSchema.parse(request.body);
    const product = await prisma.product.findFirst({
      where: {
        OR: [
          ...(body.productId ? [{ id: body.productId }] : []),
          ...(body.sku ? [{ sku: body.sku.trim().toUpperCase() }] : [])
        ]
      }
    });
    if (!product) throw new AppError(404, 'PRODUCT_NOT_FOUND', 'کالای انتخاب‌شده برای سفارش یافت نشد.');

    const po = await prisma.purchaseOrder.create({
      data: {
        productId: product.id,
        supplier: body.supplier,
        requestedQty: body.requestedQty,
        notes: body.notes
      },
      include: { product: true }
    });
    return reply.status(201).send({ ok: true, data: po });
  });

  app.get('/api/v1/inventory/weighings', { preHandler: [requirePermission('inventory')] }, async () => {
    const logs = await prisma.weighingLog.findMany({ orderBy: { createdAt: 'desc' } });
    const totalGrams = logs.reduce((s, l) => s + l.netWeightGrams, 0);
    return { ok: true, data: { logs, totalGrams, count: logs.length } };
  });

  app.post('/api/v1/inventory/weighings', { preHandler: [requirePermission('inventory')] }, async (request, reply) => {
    const body = weighingSchema.parse(request.body);
    const now = new Date();
    const defaultTime = `${String(now.getHours()).padStart(2, '0')}:${String(now.getMinutes()).padStart(2, '0')}`;

    const created = await prisma.weighingLog.create({
      data: {
        timeLabel: body.timeLabel || defaultTime,
        staffName: body.staffName,
        clientName: body.clientName,
        formula: body.formula,
        netWeightGrams: body.netWeightGrams,
        residueLabel: body.residueLabel,
        efficiencyPercent: body.efficiencyPercent
      }
    });
    return reply.status(201).send({ ok: true, data: created });
  });
}
