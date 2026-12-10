import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { AppError } from '../lib/errors.js';
import { normalizeIranianMobile } from '../lib/auth.js';
import { requirePermission } from '../lib/rbac.js';

const clientCreateSchema = z.object({
  fullName: z.string().min(2),
  mobile: z.string().min(10),
  birthdate: z.string().optional(),
  tier: z.enum(['BLOSSOM', 'GOLD_ROSE', 'DIAMOND_VIP', 'ROYAL_BRIDE']).default('BLOSSOM'),
  hairProfile: z.record(z.unknown()).optional(),
  homecarePrescription: z.array(z.record(z.unknown())).optional(),
  initialNote: z.string().optional()
});

const sessionCreateSchema = z.object({
  treatmentType: z.string().min(2),
  stylistName: z.string().min(2),
  dateShamsi: z.string().default('امروز'),
  durationHours: z.string().optional(),
  price: z.number().int().min(0).default(0),
  thermalSetting: z.string().optional(),
  formulaText: z.string().min(2),
  notes: z.string().optional()
});

const scanCreateSchema = z.object({
  label: z.string().min(2),
  scanType: z.enum(['BEFORE', 'AFTER', 'MICROSCOPIC']).default('MICROSCOPIC'),
  dateShamsi: z.string().default('امروز'),
  imageUrl: z.string().min(1),
  notes: z.string().optional()
});

export async function crmRoutes(app: FastifyInstance): Promise<void> {
  app.get('/api/v1/clients', { preHandler: [requirePermission('crm')] }, async (request) => {
    const { search } = z.object({ search: z.string().optional() }).parse(request.query);
    const where: Record<string, unknown> = {};
    if (search && search.trim()) {
      where.OR = [
        { fullName: { contains: search.trim(), mode: 'insensitive' } },
        { mobile: { contains: search.trim() } },
        { crmCode: { contains: search.trim(), mode: 'insensitive' } }
      ];
    }

    const clients = await prisma.user.findMany({
      where,
      include: {
        sessions: { orderBy: { createdAt: 'desc' }, take: 3 },
        _count: { select: { appointments: true, orders: true, sessions: true } }
      },
      orderBy: { createdAt: 'desc' }
    });

    return { ok: true, data: clients };
  });

  app.post('/api/v1/clients', { preHandler: [requirePermission('crm')] }, async (request, reply) => {
    const body = clientCreateSchema.parse(request.body);
    const mobile = normalizeIranianMobile(body.mobile);
    const count = await prisma.user.count();

    const created = await prisma.user.create({
      data: {
        fullName: body.fullName.trim(),
        mobile,
        birthdate: body.birthdate,
        tier: body.tier,
        crmCode: `#CRM-${1100 + count + 1}`,
        loyaltyPoints: 200,
        hairProfile: (body.hairProfile || {}) as any,
        homecarePrescription: (body.homecarePrescription || []) as any,
        sessions: {
          create: {
            treatmentType: 'مشاوره تریکولوژی و افتتاح پرونده',
            stylistName: request.user.fullName,
            dateShamsi: 'امروز',
            durationHours: '۲۰ دقیقه',
            formulaText: body.initialNote || 'آنالیز اولیه سلامت ساقه مو',
            notes: body.initialNote || 'پرونده الکترونیک ۳۶۰ درجه تشکیل گردید.'
          }
        }
      },
      include: { sessions: true, scans: true }
    });

    return reply.status(201).send({ ok: true, data: created });
  });

  app.get('/api/v1/clients/:id', { preHandler: [requirePermission('crm')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const client = await prisma.user.findFirst({
      where: { OR: [{ id }, { crmCode: id }, { mobile: id }] },
      include: {
        sessions: { orderBy: { createdAt: 'desc' } },
        scans: { orderBy: { createdAt: 'desc' } },
        appointments: { orderBy: { createdAt: 'desc' }, take: 15 },
        orders: { orderBy: { createdAt: 'desc' }, take: 15 }
      }
    });
    if (!client) throw new AppError(404, 'CLIENT_NOT_FOUND', 'پرونده کلاینت یافت نشد.');
    return { ok: true, data: client };
  });

  app.patch('/api/v1/clients/:id', { preHandler: [requirePermission('crm')] }, async (request) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = clientCreateSchema.partial().parse(request.body);
    const updated = await prisma.user.update({
      where: { id },
      data: {
        ...(body.fullName ? { fullName: body.fullName.trim() } : {}),
        ...(body.mobile ? { mobile: normalizeIranianMobile(body.mobile) } : {}),
        ...(body.birthdate !== undefined ? { birthdate: body.birthdate } : {}),
        ...(body.tier ? { tier: body.tier } : {}),
        ...(body.hairProfile ? { hairProfile: body.hairProfile as any } : {}),
        ...(body.homecarePrescription ? { homecarePrescription: body.homecarePrescription as any } : {})
      }
    });
    return { ok: true, data: updated };
  });

  app.post('/api/v1/clients/:id/sessions', { preHandler: [requirePermission('crm')] }, async (request, reply) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = sessionCreateSchema.parse(request.body);
    const client = await prisma.user.findUnique({ where: { id } });
    if (!client) throw new AppError(404, 'CLIENT_NOT_FOUND', 'کلاینت مورد نظر یافت نشد.');

    const session = await prisma.clientSession.create({
      data: { clientId: client.id, ...body }
    });
    return reply.status(201).send({ ok: true, data: session });
  });

  app.post('/api/v1/clients/:id/scans', { preHandler: [requirePermission('crm')] }, async (request, reply) => {
    const { id } = z.object({ id: z.string() }).parse(request.params);
    const body = scanCreateSchema.parse(request.body);
    const client = await prisma.user.findUnique({ where: { id } });
    if (!client) throw new AppError(404, 'CLIENT_NOT_FOUND', 'کلاینت مورد نظر یافت نشد.');

    const scan = await prisma.clientScan.create({
      data: { clientId: client.id, ...body }
    });
    return reply.status(201).send({ ok: true, data: scan });
  });
}
