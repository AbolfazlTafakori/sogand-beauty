import type { FastifyError, FastifyInstance, FastifyReply, FastifyRequest } from 'fastify';
import { ZodError } from 'zod';
import { Prisma } from '@prisma/client';

export class AppError extends Error {
  public readonly statusCode: number;
  public readonly code: string;
  public readonly details?: unknown;

  constructor(statusCode: number, code: string, message: string, details?: unknown) {
    super(message);
    this.name = 'AppError';
    this.statusCode = statusCode;
    this.code = code;
    this.details = details;
  }
}

export function registerErrorHandlers(app: FastifyInstance): void {
  app.setErrorHandler((err: FastifyError | Error, request: FastifyRequest, reply: FastifyReply) => {
    if (err instanceof AppError) {
      return reply.status(err.statusCode).send({
        ok: false,
        error: {
          code: err.code,
          message: err.message,
          ...(err.details !== undefined ? { details: err.details } : {})
        }
      });
    }

    if (err instanceof ZodError) {
      return reply.status(400).send({
        ok: false,
        error: {
          code: 'VALIDATION_ERROR',
          message: 'اطلاعات ارسالی نامعتبر یا ناقص است.',
          details: err.issues.map((issue) => ({
            path: issue.path.join('.'),
            message: issue.message
          }))
        }
      });
    }

    if (err instanceof Prisma.PrismaClientKnownRequestError) {
      if (err.code === 'P2002') {
        return reply.status(409).send({
          ok: false,
          error: {
            code: 'UNIQUE_CONFLICT',
            message: 'این مقدار پیش‌تر در سیستم ثبت شده است و تکراری می‌باشد.',
            details: err.meta
          }
        });
      }
      if (err.code === 'P2025') {
        return reply.status(404).send({
          ok: false,
          error: {
            code: 'RECORD_NOT_FOUND',
            message: 'رکورد مورد نظر در پایگاه داده یافت نشد.'
          }
        });
      }
      if (err.code === 'P2003') {
        return reply.status(400).send({
          ok: false,
          error: {
            code: 'FOREIGN_KEY_CONFLICT',
            message: 'شناسه مرتبط یا ارجاع ثبت‌شده در پایگاه داده معتبر نیست.'
          }
        });
      }
      if (err.code === 'P2023') {
        return reply.status(400).send({
          ok: false,
          error: {
            code: 'INVALID_IDENTIFIER',
            message: 'فرمت شناسه ارسال‌شده معتبر نیست.'
          }
        });
      }
    }

    if (err instanceof Prisma.PrismaClientValidationError) {
      return reply.status(400).send({
        ok: false,
        error: {
          code: 'DATABASE_VALIDATION_ERROR',
          message: 'ساختار یا نوع داده‌های ارسالی با مدل پایگاه داده همخوانی ندارد.'
        }
      });
    }

    if (err instanceof SyntaxError || (err as FastifyError).code === 'FST_ERR_CTP_INVALID_JSON_BODY') {
      return reply.status(400).send({
        ok: false,
        error: {
          code: 'INVALID_JSON',
          message: 'بدنه JSON درخواست نامعتبر است.'
        }
      });
    }

    const statusCode = (err as FastifyError).statusCode || 500;
    if (statusCode === 429) {
      return reply.status(429).send({
        ok: false,
        error: {
          code: 'RATE_LIMIT_EXCEEDED',
          message: 'تعداد درخواست‌های شما بیش از حد مجاز است؛ لطفاً چند لحظه دیگر تلاش کنید.'
        }
      });
    }

    if (statusCode >= 400 && statusCode < 500) {
      return reply.status(statusCode).send({
        ok: false,
        error: {
          code: (err as FastifyError).code || 'BAD_REQUEST',
          message: err.message || 'درخواست نامعتبر است.'
        }
      });
    }

    request.log.error({ err }, 'Unhandled backend error');
    return reply.status(500).send({
      ok: false,
      error: {
        code: 'INTERNAL_SERVER_ERROR',
        message: 'خطای داخلی سرور رخ داده است؛ لطفاً مجدداً تلاش کنید.'
      }
    });
  });
}
