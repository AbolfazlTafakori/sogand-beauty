import type { FastifyInstance } from 'fastify';
import { z } from 'zod';
import { prisma } from '../lib/prisma.js';
import { requireStaff } from '../lib/rbac.js';

const leadBodySchema = z.object({
  fullName: z.string().optional(),
  phoneOrEmail: z.string().min(4),
  payload: z.record(z.unknown()).default({}),
  attachments: z.array(z.string()).optional()
});

export async function leadsRoutes(app: FastifyInstance): Promise<void> {
  const createLead = (type: 'CONSULTATION' | 'BRIDAL' | 'MODEL' | 'CAREER' | 'NEWSLETTER') => {
    return async (request: any, reply: any) => {
      const body = leadBodySchema.parse(request.body);
      const created = await prisma.leadSubmission.create({
        data: {
          type,
          fullName: body.fullName?.trim(),
          phoneOrEmail: body.phoneOrEmail.trim(),
          payload: body.payload as any,
          attachments: body.attachments || []
        }
      });
      return reply.status(201).send({ ok: true, data: created });
    };
  };

  app.post('/api/v1/leads/consultation', createLead('CONSULTATION'));
  app.post('/api/v1/leads/bridal', createLead('BRIDAL'));
  app.post('/api/v1/leads/model', createLead('MODEL'));
  app.post('/api/v1/leads/career', createLead('CAREER'));
  app.post('/api/v1/leads/newsletter', createLead('NEWSLETTER'));

  app.get('/api/v1/leads', { preHandler: [requireStaff] }, async (request) => {
    const { type } = z.object({ type: z.string().optional() }).parse(request.query);
    const leads = await prisma.leadSubmission.findMany({
      where: type ? { type: type as any } : undefined,
      orderBy: { createdAt: 'desc' }
    });
    return { ok: true, data: leads };
  });
}
