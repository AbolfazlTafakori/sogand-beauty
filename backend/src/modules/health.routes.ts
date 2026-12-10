import type { FastifyInstance } from 'fastify';
import { prisma } from '../lib/prisma.js';

export async function healthRoutes(app: FastifyInstance): Promise<void> {
  app.get('/api/v1/health', async () => {
    await prisma.$queryRaw`SELECT 1`;
    return {
      ok: true,
      data: {
        status: 'healthy',
        service: 'sogand-salon-backend',
        database: 'connected',
        demoMode: process.env.NODE_ENV !== 'production',
        timestamp: new Date().toISOString()
      }
    };
  });
}
