import crypto from 'node:crypto';
import { AppError } from './errors.js';

const UNSAFE_JWT_SECRETS = new Set([
  'sogand_gloss_dream_dev_jwt_secret_key_change_in_production_2026',
  'sogand_gloss_dream_prod_jwt_secret_change_in_deploy_2026',
  'change_me',
  'secret',
  'jwt_secret',
  'your_super_secret'
]);

export function getJwtSecret(): string {
  const secret = (process.env.JWT_SECRET || '').trim();
  const isProd = process.env.NODE_ENV === 'production';

  if (isProd) {
    if (
      !secret ||
      secret.length < 32 ||
      UNSAFE_JWT_SECRETS.has(secret.toLowerCase()) ||
      /change[_-]?(in|during)[_-]?(production|deploy)|replace[_-]?with/i.test(secret)
    ) {
      throw new Error(
        'FATAL: JWT_SECRET must be set to a cryptographically strong string (>= 32 chars) in production.'
      );
    }
    return secret;
  }

  return secret || 'sogand_gloss_dream_dev_jwt_secret_key_change_in_production_2026';
}

export function hashSecret(plain: string): string {
  const salt = crypto.randomBytes(16).toString('hex');
  const derived = crypto.scryptSync(plain, salt, 64).toString('hex');
  return `${salt}:${derived}`;
}

export function verifySecret(plain: string, storedHash: string): boolean {
  const parts = String(storedHash || '').split(':');
  if (parts.length !== 2) return false;
  const [salt, keyHex] = parts;
  if (!salt || !keyHex) return false;
  try {
    const keyBuf = Buffer.from(keyHex, 'hex');
    const derived = crypto.scryptSync(plain, salt, keyBuf.length);
    if (derived.length !== keyBuf.length) return false;
    return crypto.timingSafeEqual(derived, keyBuf);
  } catch {
    return false;
  }
}

export function toLatinDigits(str: string): string {
  return String(str || '')
    .replace(/[۰-۹]/g, (d) => String('۰۱۲۳۴۵۶۷۸۹'.indexOf(d)))
    .replace(/[٠-٩]/g, (d) => String('٠١٢٣٤٥٦٧٨٩'.indexOf(d)));
}

export function toPersianDigits(input: string | number): string {
  const digits = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];
  return String(input).replace(/\d/g, (d) => digits[Number(d)]);
}

export function normalizeIranianMobile(raw: string): string {
  const normalized = toLatinDigits(raw)
    .replace(/[\s\-()]+/g, '')
    .replace(/^(\+98|0098)/, '0');
  if (!/^09\d{9}$/.test(normalized)) {
    throw new AppError(400, 'INVALID_MOBILE', 'شماره موبایل معتبر نیست (فرمت صحیح: 09123456789).');
  }
  return normalized;
}

export function formatTomanPersian(amount: number): string {
  return Number(amount).toLocaleString('fa-IR');
}

export function generateTrackingCode(prefix = 'SOG'): string {
  const num = crypto.randomInt(100000, 999999);
  return `${prefix}-${num}`;
}

export function generateRrn(): string {
  return String(crypto.randomInt(100000000000, 999999999999));
}
