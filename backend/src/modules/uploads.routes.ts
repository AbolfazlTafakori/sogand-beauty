import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { pipeline } from 'node:stream/promises';
import type { FastifyInstance } from 'fastify';
import { AppError } from '../lib/errors.js';

const ALLOWED_MIME_EXT: Record<string, string> = {
  'image/jpeg': '.jpg',
  'image/jpg': '.jpg',
  'image/png': '.png',
  'image/webp': '.webp',
  'application/pdf': '.pdf'
};

export async function uploadsRoutes(app: FastifyInstance, opts: { uploadsDir: string }): Promise<void> {
  const isTest = process.env.NODE_ENV === 'test';
  fs.mkdirSync(opts.uploadsDir, { recursive: true });

  app.post('/api/v1/uploads', {
    config: { rateLimit: { max: isTest ? 200 : 30, timeWindow: '5 minutes' } }
  }, async (request, reply) => {
    const file = await request.file();
    if (!file) {
      throw new AppError(400, 'FILE_REQUIRED', 'هیچ فایلی برای بارگذاری ارسال نشده است.');
    }

    const ext = ALLOWED_MIME_EXT[file.mimetype];
    if (!ext) {
      throw new AppError(400, 'INVALID_FILE_TYPE', 'فرمت فایل مجاز نیست. فرمت‌های مجاز: JPG، PNG، WebP و PDF.');
    }

    const safeName = `${crypto.randomUUID()}${ext}`;
    const resolvedDir = path.resolve(opts.uploadsDir);
    const destPath = path.resolve(resolvedDir, safeName);
    if (!destPath.startsWith(resolvedDir + path.sep)) {
      throw new AppError(400, 'INVALID_UPLOAD_PATH', 'مسیر ذخیره‌سازی فایل نامعتبر است.');
    }
    await pipeline(file.file, fs.createWriteStream(destPath));

    if (file.file.truncated) {
      fs.rmSync(destPath, { force: true });
      throw new AppError(413, 'FILE_TOO_LARGE', 'حجم فایل بیش از سقف مجاز ۱۰ مگابایت است.');
    }

    const stat = fs.statSync(destPath);
    return reply.status(201).send({
      ok: true,
      data: {
        url: `/uploads/${safeName}`,
        filename: safeName,
        mimetype: file.mimetype,
        size: stat.size
      }
    });
  });
}
