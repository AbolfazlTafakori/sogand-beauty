import { Prisma } from '@prisma/client';

/**
 * Retry a unit of work that may race on a human-readable sequential code
 * (orderCode, crmCode, invoiceNumber, …). Those codes are derived from a
 * `count() + 1`, which is not atomic: two concurrent requests can compute the
 * same code and the second `create` then fails with a unique-constraint
 * violation (Prisma P2002). Wrapping the whole transaction here re-runs it from
 * scratch on P2002 — safe because the failed transaction has already rolled
 * back atomically — so the retry recomputes a fresh code instead of surfacing a
 * spurious 409 to the user.
 */
export async function withCodeRetry<T>(fn: () => Promise<T>, attempts = 5): Promise<T> {
  let lastErr: unknown;
  for (let i = 0; i < attempts; i += 1) {
    try {
      return await fn();
    } catch (err) {
      if (err instanceof Prisma.PrismaClientKnownRequestError && err.code === 'P2002') {
        lastErr = err;
        continue;
      }
      throw err;
    }
  }
  throw lastErr;
}
