import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { AppError } from '../lib/errors.js';
import { generateRrn } from '../lib/auth.js';
import { requirePermission } from '../lib/rbac.js';

const posTxSchema = z.object({
  clientId: z.string().optional().nullable(),
  clientName: z.string().min(2).default('مشتری حضوری سالن'),
  items: z.array(
    z.object({
      sku: z.string().optional(),
      title: z.string().min(1),
      quantity: z.number().int().min(1).max(999),
      unitPrice: z.number().int().min(0).max(500_000_000),
      artist: z.string().optional()
    })
  ).min(1),
  discountPercent: z.number().int().min(0).max(50).default(0),
  redeemPoints: z.boolean().default(false),
  paymentMethod: z.enum(['POS_SAMAN', 'CARD_TRANSFER', 'CASH', 'SPLIT']).default('POS_SAMAN')
});

const expenseSchema = z.object({
  title: z.string().min(2),
  category: z.string().min(2),
  amount: z.number().int().min(1).max(500_000_000),
  paymentSource: z.string().min(2),
  receiptUrl: z.string().optional().nullable()
});

export async function posRoutes(app: FastifyInstance): Promise<void> {
  app.get('/api/v1/pos/catalog', { preHandler: [requirePermission('pos')] }, async () => {
    const [services, products, courses] = await Promise.all([
      prisma.service.findMany({ orderBy: { code: 'asc' } }),
      prisma.product.findMany({ where: { isActive: true }, orderBy: { createdAt: 'asc' } }),
      prisma.course.findMany({ orderBy: { createdAt: 'asc' } })
    ]);
    return { ok: true, data: { services, products, courses } };
  });

  app.get('/api/v1/pos/transactions', { preHandler: [requirePermission('pos')] }, async () => {
    const transactions = await prisma.posTransaction.findMany({ orderBy: { createdAt: 'desc' }, take: 50 });
    const shiftTotal = transactions.reduce((sum, t) => sum + t.totalPaid, 0);
    return { ok: true, data: { transactions, count: transactions.length, shiftTotal } };
  });

  app.post('/api/v1/pos/transactions', { preHandler: [requirePermission('pos')] }, async (request, reply) => {
    const body = posTxSchema.parse(request.body);

    const created = await prisma.$transaction(async (tx) => {
      const subtotal = body.items.reduce((sum, item) => sum + item.unitPrice * item.quantity, 0);
      const discountAmount = Math.round(subtotal * (body.discountPercent / 100));
      const afterDisc = Math.max(0, subtotal - discountAmount);

      let pointsDiscount = 0;
      let pointsRedeemed = 0;
      let verifiedClient = null;
      if (body.clientId) {
        verifiedClient = await tx.user.findUnique({ where: { id: body.clientId } });
        if (!verifiedClient) {
          throw new AppError(404, 'CLIENT_NOT_FOUND', 'مشتری انتخاب‌شده در CRM یافت نشد.');
        }
        if (body.redeemPoints && verifiedClient.loyaltyPoints > 0) {
          const maxCash = verifiedClient.loyaltyPoints * 100;
          pointsDiscount = Math.min(afterDisc, maxCash);
          pointsRedeemed = Math.min(verifiedClient.loyaltyPoints, Math.ceil(pointsDiscount / 100));
          await tx.user.updateMany({
            where: { id: verifiedClient.id, loyaltyPoints: { gte: pointsRedeemed } },
            data: { loyaltyPoints: { decrement: pointsRedeemed } }
          });
        }
      }

      const totalPaid = Math.max(0, afterDisc - pointsDiscount);
      const txCount = await tx.posTransaction.count();
      const invoiceNumber = `INV-${8492 + txCount + 1}`;
      const rrn = generateRrn();

      if (verifiedClient && totalPaid >= 100000) {
        const earned = Math.floor(totalPaid / 100000) * 10;
        await tx.user.update({
          where: { id: verifiedClient.id },
          data: { loyaltyPoints: { increment: earned } }
        });
      }

      const posTx = await tx.posTransaction.create({
        data: {
          invoiceNumber,
          clientId: body.clientId || null,
          clientName: body.clientName,
          cashierId: request.user.sub,
          items: body.items as any,
          subtotal,
          discountAmount,
          pointsDiscount,
          totalPaid,
          paymentMethod: body.paymentMethod,
          rrn
        }
      });

      await tx.securityAuditLog.create({
        data: {
          actorId: request.user.sub,
          actorName: request.user.fullName,
          action: `ثبت فاکتور صندوق POS شماره ${invoiceNumber} برای ${body.clientName} به مبلغ ${totalPaid.toLocaleString('fa-IR')} تومان`,
          target: `POS:${invoiceNumber}`,
          ipAddress: request.ip
        }
      });

      return posTx;
    });

    return reply.status(201).send({ ok: true, data: created });
  });

  app.get('/api/v1/expenses', { preHandler: [requirePermission('pos')] }, async () => {
    const expenses = await prisma.expenseLog.findMany({ orderBy: { createdAt: 'desc' } });
    const totalExpenses = expenses.reduce((s, e) => s + e.amount, 0);
    return { ok: true, data: { expenses, totalExpenses } };
  });

  app.post('/api/v1/expenses', { preHandler: [requirePermission('pos')] }, async (request, reply) => {
    const body = expenseSchema.parse(request.body);
    const created = await prisma.expenseLog.create({
      data: {
        ...body,
        createdBy: request.user.fullName
      }
    });
    return reply.status(201).send({ ok: true, data: created });
  });
}
