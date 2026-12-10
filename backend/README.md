# Sogand Salon & Academy (Gloss Dream) — Backend API

Production-grade REST API built with **Node.js**, **TypeScript (strict)**, **Fastify v5**, **Prisma ORM**, **PostgreSQL 16**, and **Zod**.

## Architecture

- **Framework:** Fastify v5 with CORS, Helmet, JWT (`@fastify/jwt`), Multipart (`@fastify/multipart` up to 10MB), Rate Limiting (`@fastify/rate-limit`), and Static serving (`@fastify/static`).
- **Database:** PostgreSQL 16 via Prisma (`prisma/schema.prisma` + versioned migrations + idempotent `prisma/seed.ts`).
- **Security:** `crypto.scryptSync` + per-record random salt + `crypto.timingSafeEqual`, strict role & permission matrix enforcement (`OWNER`, `BRANCH_MANAGER`, `RECEPTION`, `CASHIER`, `ACADEMY_ADMIN`, `STYLIST`), and immutable Super Admin (`isProtected`) protection.
- **Currency Integrity:** All Toman amounts stored strictly as integers (`Int`). Zero floats for pricing, commissions, or discounts.

## Seeded Development Credentials

All seeded staff accounts share the default development password **`Sogand@1403`**:

| Role | Username | Staff Code | Landing Page |
| --- | --- | --- | --- |
| `OWNER` (Protected Super Admin) | `director.sogand` | `ADMIN-001` | `admin-reception.html` |
| `RECEPTION` | `reception.saadati` | `REC-002` | `admin-reception.html` |
| `BRANCH_MANAGER` | `manager.afshar` | `MGR-001` | `admin-reception.html` |
| `CASHIER` | `mahsa.noori` | `FIN-001` | `pos-cashier.html` |
| `ACADEMY_ADMIN` | `academy.admin` | `ACD-001` | `admin-cms.html` |
| `STYLIST` | `master.radfar` | `STY-001` | `staff-portal.html` |

Customer OTP flow: calling `POST /api/v1/auth/otp/request` in non-production environments returns `devOtp` in JSON alongside persisting the hashed 5-digit OTP for verification.

## API Routes (`/api/v1/*`)

- **Health:** `GET /api/v1/health`
- **Auth:** `POST /api/v1/auth/otp/request`, `POST /api/v1/auth/otp/verify`, `POST /api/v1/auth/register`, `POST /api/v1/auth/admin/login`, `POST /api/v1/auth/admin/recover-password`, `GET /api/v1/auth/me`
- **CMS:** `GET/PUT /api/v1/cms/config`, `GET/POST/PUT/DELETE /api/v1/cms/blog`, `GET /api/v1/cms/blog/:slug`, `POST /api/v1/cms/blog/:slug/comments`, `GET/POST/PUT/DELETE /api/v1/cms/gallery`, `GET/POST /api/v1/cms/reviews`, `GET /api/v1/cms/reviews/all`, `PATCH /api/v1/cms/reviews/:id/moderate`
- **Services & Promos:** `GET /api/v1/services`, `GET /api/v1/services/:slug`, `POST/PATCH/DELETE /api/v1/services/:id`, `POST /api/v1/promos/validate`, `GET/POST/PATCH/DELETE /api/v1/promos`
- **Appointments:** `GET /api/v1/appointments/availability`, `POST /api/v1/appointments`, `GET /api/v1/appointments/mine`, `PATCH /api/v1/appointments/:id/cancel`, `GET/POST/PATCH/DELETE /api/v1/appointments`, `GET/POST/DELETE /api/v1/calendar/blocks`, `POST /api/v1/appointments/:id/photos`
- **Shop & Orders:** `GET /api/v1/products`, `GET /api/v1/products/:id`, `POST /api/v1/orders/checkout`, `GET/POST /api/v1/orders`, `PATCH /api/v1/orders/:id/status`, `GET /api/v1/orders/export.csv`
- **CRM 360°:** `GET/POST /api/v1/clients`, `GET/PATCH /api/v1/clients/:id`, `POST /api/v1/clients/:id/sessions`, `POST /api/v1/clients/:id/scans`
- **POS & Expenses:** `GET /api/v1/pos/catalog`, `GET/POST /api/v1/pos/transactions`, `GET/POST /api/v1/expenses`
- **Staff, RBAC, Shifts & Commissions:** `GET/POST/PATCH /api/v1/staff/accounts`, `GET /api/v1/staff/audit-logs`, `GET/PUT /api/v1/staff/shifts`, `POST /api/v1/staff/shifts/leave`, `GET /api/v1/staff/commissions`, `POST /api/v1/staff/commissions/settle`, `GET /api/v1/staff/commissions/paya.csv`
- **Inventory & Weighing:** `GET/PATCH /api/v1/inventory/items`, `POST /api/v1/inventory/entries`, `GET/POST /api/v1/inventory/purchase-orders`, `GET/POST /api/v1/inventory/weighings`
- **Academy & LMS:** `GET/PATCH /api/v1/academy/courses`, `GET/POST /api/v1/academy/workshops/seats|bookings`, `GET/POST /api/v1/academy/notes`, `GET/POST /api/v1/academy/questions`, `POST /api/v1/academy/assignments`, `POST /api/v1/academy/exams/submit`, `GET/POST /api/v1/academy/certificates`
- **Leads & Uploads:** `POST /api/v1/leads/{consultation,bridal,model,career,newsletter}`, `GET /api/v1/leads`, `POST /api/v1/uploads`

## Running Locally

```bash
# 1. Start PostgreSQL from repo root
docker compose up -d postgres

# 2. Install, migrate, seed & run dev API
cd backend
npm install
npx prisma migrate deploy
npx prisma db seed
npm run dev
```
