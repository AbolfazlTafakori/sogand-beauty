import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { AppError } from '../lib/errors.js';
import { requirePermission } from '../lib/rbac.js';

const serviceSchema = z.object({
  code: z.string().min(2),
  slug: z.string().min(2),
  title: z.string().min(2),
  category: z.enum(['keratin', 'botox', 'color', 'haircut', 'styling', 'nail', 'lash', 'skincare', 'therapy']),
  description: z.string().min(3),
  durationMinutes: z.number().int().min(15).max(600),
  basePrice: z.number().int().min(0),
  depositPercent: z.number().int().min(0).max(100),
  allowedArtists: z.array(z.string()).default(['سوگند احمدی']),
  isOnlineBookable: z.boolean().default(true),
  rating: z.number().min(1).max(5).default(4.9),
  badges: z.array(z.string()).optional()
});

const promoSchema = z.object({
  code: z.string().min(3).max(32),
  discountPercent: z.number().int().min(1).max(80),
  minOrderAmount: z.number().int().min(0).default(0),
  maxUses: z.number().int().min(1).nullable().optional(),
  expiresAt: z.string().datetime().nullable().optional(),
  isActive: z.boolean().default(true)
});

export async function servicesRoutes(app: FastifyInstance): Promise<void> {
  app.get('/api/v1/services', async (request) => {
    const q = z.object({
      category: z.string().optional(),
      search: z.string().optional(),
      bookableOnly: z.string().optional()
    }).parse(request.query);

    const where: Record<string, unknown> = {};
    if (q.category && q.category !== 'all') where.category = q.category;
    if (q.bookableOnly === 'true') where.isOnlineBookable = true;
    if (q.search) {
      where.OR = [
        { title: { contains: q.search, mode: 'insensitive' } },
        { description: { contains: q.search, mode: 'insensitive' } }
      ];
    }

    const services = await prisma.service.findMany({ where, orderBy: { code: 'asc' } });
    return { ok: true, data: services };
  });

  app.get('/api/v1/services/:slug', async (request) => {
    const { slug } = z.object({ slug: z.string() }).parse(request.params);
    const service = await prisma.service.findFirst({
      where: { OR: [{ slug }, { code: slug }, { id: slug }] }
    });
    if (!service) throw new AppError(404, 'SERVICE_NOT_FOUND', 'خدمت مورد نظر یافت نشد.');
    return { ok: true, data: service };
  });

  app.post('/api/v1/services', { preHandler: [requirePermission('pricing')] }, async (request, reply) => {
    const body = serviceSchema.parse(request.body);
    const created = await prisma.service.create({ data: body });
    return reply.status(201).send({ ok: true, data: created });
  });

  app.patch('/api/v1/services/:id', { preHandler: [requirePermission('pricing')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = serviceSchema.partial().parse(request.body);
    const updated = await prisma.service.update({ where: { id }, data: body });
    return { ok: true, data: updated };
  });

  app.delete('/api/v1/services/:id', { preHandler: [requirePermission('pricing')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    await prisma.service.delete({ where: { id } });
    return { ok: true, data: { deleted: true, id } };
  });

  app.post('/api/v1/promos/validate', async (request) => {
    const body = z.object({
      code: z.string().min(2),
      subtotal: z.number().int().min(0)
    }).parse(request.body);

    const promo = await prisma.promoCode.findUnique({
      where: { code: body.code.trim().toUpperCase() }
    });

    if (!promo || !promo.isActive) {
      throw new AppError(400, 'INVALID_PROMO', 'کد تخفیف واردشده معتبر نیست یا غیرفعال شده است.');
    }
    if (promo.expiresAt && promo.expiresAt.getTime() < Date.now()) {
      throw new AppError(400, 'PROMO_EXPIRED', 'مهلت استفاده از این کد تخفیف به پایان رسیده است.');
    }
    if (promo.maxUses !== null && promo.usedCount >= promo.maxUses) {
      throw new AppError(400, 'PROMO_LIMIT_REACHED', 'سقف مجاز استفاده از این کد تخفیف تکمیل شده است.');
    }
    if (body.subtotal < promo.minOrderAmount) {
      throw new AppError(400, 'PROMO_MIN_AMOUNT', `حداقل مبلغ سبد خرید برای این کد ${promo.minOrderAmount.toLocaleString('fa-IR')} تومان است.`);
    }

    const discountAmount = Math.round(body.subtotal * (promo.discountPercent / 100));
    return {
      ok: true,
      data: {
        code: promo.code,
        discountPercent: promo.discountPercent,
        discountAmount,
        finalAfterPromo: Math.max(0, body.subtotal - discountAmount)
      }
    };
  });

  app.get('/api/v1/promos', { preHandler: [requirePermission('pricing')] }, async () => {
    const promos = await prisma.promoCode.findMany({ orderBy: { createdAt: 'desc' } });
    return { ok: true, data: promos };
  });

  app.post('/api/v1/promos', { preHandler: [requirePermission('pricing')] }, async (request, reply) => {
    const body = promoSchema.parse(request.body);
    const created = await prisma.promoCode.create({
      data: {
        code: body.code.trim().toUpperCase(),
        discountPercent: body.discountPercent,
        minOrderAmount: body.minOrderAmount,
        maxUses: body.maxUses ?? null,
        expiresAt: body.expiresAt ? new Date(body.expiresAt) : null,
        isActive: body.isActive
      }
    });
    return reply.status(201).send({ ok: true, data: created });
  });

  app.patch('/api/v1/promos/:id', { preHandler: [requirePermission('pricing')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = promoSchema.partial().parse(request.body);
    const updated = await prisma.promoCode.update({
      where: { id },
      data: {
        ...body,
        ...(body.code ? { code: body.code.trim().toUpperCase() } : {}),
        ...(body.expiresAt !== undefined ? { expiresAt: body.expiresAt ? new Date(body.expiresAt) : null } : {})
      }
    });
    return { ok: true, data: updated };
  });

  app.delete('/api/v1/promos/:id', { preHandler: [requirePermission('pricing')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    await prisma.promoCode.delete({ where: { id } });
    return { ok: true, data: { deleted: true, id } };
  });
}
