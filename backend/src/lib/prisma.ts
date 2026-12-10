import { PrismaClient } from '@prisma/client';

const globalForPrisma = globalThis as unknown as {
  __sogandPrisma?: PrismaClient;
};

export const prisma =
  globalForPrisma.__sogandPrisma ||
  new PrismaClient({
    log: process.env.NODE_ENV === 'development' ? ['error', 'warn'] : ['error']
  });

if (process.env.NODE_ENV !== 'production') {
  globalForPrisma.__sogandPrisma = prisma;
}
