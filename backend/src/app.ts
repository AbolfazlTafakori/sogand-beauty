import 'dotenv/config';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import Fastify from 'fastify';
import cors from '@fastify/cors';
import helmet from '@fastify/helmet';
import jwt from '@fastify/jwt';
import multipart from '@fastify/multipart';
import rateLimit from '@fastify/rate-limit';
import fastifyStatic from '@fastify/static';

import { registerErrorHandlers } from './lib/errors.js';
import { getJwtSecret } from './lib/auth.js';
import { validateSmsStartupConfig } from './lib/sms/sms.service.js';
import { validatePaymentStartupConfig } from './lib/payments/payment.service.js';
import { healthRoutes } from './modules/health.routes.js';
import { authRoutes } from './modules/auth.routes.js';
import { cmsRoutes } from './modules/cms.routes.js';
import { servicesRoutes } from './modules/services.routes.js';
import { appointmentsRoutes } from './modules/appointments.routes.js';
import { shopRoutes } from './modules/shop.routes.js';
import { crmRoutes } from './modules/crm.routes.js';
import { posRoutes } from './modules/pos.routes.js';
import { staffRoutes } from './modules/staff.routes.js';
import { inventoryRoutes } from './modules/inventory.routes.js';
import { academyRoutes } from './modules/academy.routes.js';
import { leadsRoutes } from './modules/leads.routes.js';
import { uploadsRoutes } from './modules/uploads.routes.js';
import { smsRoutes } from './modules/sms.routes.js';
import { paymentsRoutes } from './modules/payments.routes.js';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const backendRoot = path.resolve(__dirname, '..');

export async function buildApp() {
  const isProd = process.env.NODE_ENV === 'production';
  const jwtSecret = getJwtSecret();

  const app = Fastify({
    trustProxy: true,
    logger: process.env.NODE_ENV === 'test' ? false : { level: process.env.LOG_LEVEL || 'info' }
  });

  const rawAllowed = (process.env.ALLOWED_ORIGINS || process.env.CORS_ORIGIN || '').trim();
  const allowedOrigins = rawAllowed
    ? rawAllowed.split(',').map((s) => s.trim()).filter(Boolean)
    : isProd
      ? []
      : ['http://localhost:3000', 'http://localhost:4000', 'http://127.0.0.1:3000', 'http://127.0.0.1:4000'];

  await app.register(cors, {
    origin: (origin, cb) => {
      if (!origin) return cb(null, false);
      if (!isProd && allowedOrigins.length === 0) return cb(null, true);
      cb(null, allowedOrigins.includes(origin));
    },
    credentials: true
  });

  await app.register(helmet, {
    contentSecurityPolicy: {
      directives: {
        defaultSrc: ["'self'"],
        scriptSrc: ["'self'", "'unsafe-inline'", 'https://cdn.tailwindcss.com'],
        scriptSrcAttr: ["'unsafe-inline'"],
        styleSrc: ["'self'", "'unsafe-inline'", 'https://fonts.googleapis.com'],
        fontSrc: ["'self'", 'https://fonts.gstatic.com', 'data:'],
        imgSrc: ["'self'", 'data:', 'blob:', 'https://lh3.googleusercontent.com', 'https://images.unsplash.com'],
        connectSrc: ["'self'"],
        objectSrc: ["'none'"],
        baseUri: ["'self'"],
        formAction: ["'self'"],
        frameAncestors: ["'none'"],
        upgradeInsecureRequests: null
      }
    },
    frameguard: { action: 'deny' },
    noSniff: true,
    xssFilter: true,
    hsts: isProd ? { maxAge: 31536000, includeSubDomains: true } : false,
    crossOriginEmbedderPolicy: false,
    crossOriginResourcePolicy: { policy: 'cross-origin' }
  });

  await app.register(jwt, {
    secret: jwtSecret,
    sign: { expiresIn: '7d' }
  });

  await app.register(rateLimit, {
    max: process.env.NODE_ENV === 'test' ? 5000 : 300,
    timeWindow: '1 minute'
  });

  await app.register(multipart, {
    limits: {
      fileSize: 10 * 1024 * 1024,
      files: 5
    }
  });

  const uploadsDir = path.join(backendRoot, 'uploads');
  fs.mkdirSync(uploadsDir, { recursive: true });
  await app.register(fastifyStatic, {
    root: uploadsDir,
    prefix: '/uploads/',
    decorateReply: true,
    dotfiles: 'deny',
    setHeaders: (reply) => {
      reply.header('X-Content-Type-Options', 'nosniff');
      reply.header('Content-Security-Policy', "default-src 'none'; sandbox");
      reply.header('Cache-Control', 'public, max-age=86400');
    }
  });

  const frontendDistDir = path.resolve(backendRoot, '..', 'frontend', 'dist');
  if (fs.existsSync(frontendDistDir)) {
    await app.register(fastifyStatic, {
      root: frontendDistDir,
      prefix: '/',
      decorateReply: false,
      index: ['index.html'],
      dotfiles: 'deny'
    });
  }

  registerErrorHandlers(app);

  app.setNotFoundHandler((request, reply) => {
    if (request.url.startsWith('/api/') || request.url.startsWith('/uploads/')) {
      return reply.status(404).send({
        ok: false,
        error: {
          code: 'NOT_FOUND',
          message: 'مسیر درخواستی یافت نشد.'
        }
      });
    }

    const acceptsHtml = String(request.headers.accept || '').includes('text/html');
    if (acceptsHtml) {
      return reply.status(404).type('text/html; charset=utf-8').send(`<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>صفحه یافت نشد (۴۰۴) | سالن و آکادمی سوگند</title>
  <style>
    body{font-family:Vazirmatn,Tahoma,sans-serif;background:#fff8f8;color:#28161d;display:flex;align-items:center;justify-content:center;min-height:100vh;margin:0;padding:24px;text-align:center}
    .card{background:#fff;border:1px solid #debec8;border-radius:24px;padding:36px;max-width:440px;box-shadow:0 12px 32px rgba(177,14,107,.08)}
    h1{color:#b10e6b;font-size:48px;margin:0 0 8px}
    h2{font-size:20px;margin:0 0 12px}
    p{color:#574048;font-size:14px;line-height:1.8;margin:0 0 24px}
    a{display:inline-block;background:#b10e6b;color:#fff;text-decoration:none;padding:12px 24px;border-radius:999px;font-weight:700;font-size:14px}
  </style>
</head>
<body>
  <div class="card">
    <h1>۴۰۴</h1>
    <h2>صفحه مورد نظر یافت نشد</h2>
    <p>نشانی واردشده در سامانه سالن و آکادمی تخصصی مو سوگند موجود نیست یا جابه‌جا شده است.</p>
    <a href="/index.html">بازگشت به صفحه اصلی</a>
  </div>
</body>
</html>`);
    }

    return reply.status(404).send({
      ok: false,
      error: {
        code: 'PAGE_NOT_FOUND',
        message: 'صفحه مورد نظر یافت نشد.'
      }
    });
  });

  await app.register(healthRoutes);
  await app.register(authRoutes);
  await app.register(cmsRoutes);
  await app.register(servicesRoutes);
  await app.register(appointmentsRoutes);
  await app.register(shopRoutes);
  await app.register(crmRoutes);
  await app.register(posRoutes);
  await app.register(staffRoutes);
  await app.register(inventoryRoutes);
  await app.register(academyRoutes);
  await app.register(leadsRoutes);
  await app.register(uploadsRoutes, { uploadsDir });
  await app.register(smsRoutes);
  await app.register(paymentsRoutes);

  validateSmsStartupConfig(app.log);
  validatePaymentStartupConfig(app.log);

  return app;
}
