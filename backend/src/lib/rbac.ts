import type { FastifyReply, FastifyRequest } from 'fastify';
import { AppError } from './errors.js';
import { prisma } from './prisma.js';

export interface AuthJwtPayload {
  sub: string;
  kind: 'customer' | 'staff';
  role?: string;
  staffCode?: string;
  fullName: string;
  mobile: string;
  permissions?: Record<string, boolean>;
}

declare module '@fastify/jwt' {
  interface FastifyJWT {
    payload: AuthJwtPayload;
    user: AuthJwtPayload;
  }
}

export async function requireAuth(request: FastifyRequest, _reply: FastifyReply): Promise<void> {
  try {
    await request.jwtVerify();
  } catch {
    throw new AppError(401, 'UNAUTHORIZED', 'لطفاً ابتدا وارد حساب کاربری خود شوید.');
  }
}

export async function requireCustomer(request: FastifyRequest, reply: FastifyReply): Promise<void> {
  await requireAuth(request, reply);
  if (request.user.kind !== 'customer' && request.user.kind !== 'staff') {
    throw new AppError(403, 'FORBIDDEN', 'دسترسی مجاز نیست.');
  }
}

export async function requireStaff(request: FastifyRequest, reply: FastifyReply): Promise<void> {
  await requireAuth(request, reply);
  if (request.user.kind !== 'staff') {
    throw new AppError(403, 'STAFF_ONLY', 'این بخش تنها برای پرسنل و مدیران مجاز سالن است.');
  }

  const staff = await prisma.staffAccount.findUnique({
    where: { id: request.user.sub },
    select: { id: true, isActive: true, role: true, permissions: true, fullName: true }
  });

  if (!staff || !staff.isActive) {
    throw new AppError(403, 'ACCOUNT_DISABLED', 'حساب پرسنلی شما غیرفعال است یا دسترسی لغو شده است.');
  }

  request.user.role = staff.role;
  request.user.fullName = staff.fullName;
  request.user.permissions = (staff.permissions as Record<string, boolean>) || {};
}

export function requirePermission(permissionKey: string) {
  return async function permissionPreHandler(request: FastifyRequest, reply: FastifyReply): Promise<void> {
    await requireStaff(request, reply);
    if (request.user.role === 'OWNER') return;
    const perms = request.user.permissions || {};
    if (!perms[permissionKey]) {
      throw new AppError(
        403,
        'PERMISSION_DENIED',
        `حساب شما مجوز دسترسی به بخش «${permissionKey}» را ندارد.`
      );
    }
  };
}
