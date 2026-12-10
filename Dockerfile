# Stage 1: Build Vite 42-page Frontend (multi-arch resilient against missing optional platform binaries)
FROM node:22-alpine AS frontend-builder
WORKDIR /app/frontend
COPY frontend/package*.json ./
RUN npm ci --no-audit --no-fund || (rm -f package-lock.json && npm install --no-audit --no-fund)
COPY frontend/ ./
RUN npm run build || (rm -rf node_modules package-lock.json && npm install --no-audit --no-fund && npm run build)

# Stage 2: Build Fastify + TypeScript + Prisma Client
FROM node:22-alpine AS backend-builder
WORKDIR /app/backend
RUN apk add --no-cache openssl libc6-compat
COPY backend/package*.json ./
RUN npm ci --no-audit --no-fund || (rm -f package-lock.json && npm install --no-audit --no-fund)
COPY backend/prisma ./prisma
RUN npx prisma generate
COPY backend/tsconfig.json ./
COPY backend/src ./src
COPY backend/scripts ./scripts
RUN npm run build

# Stage 3: Minimal Non-Root Production Runtime (amd64 + arm64)
FROM node:22-alpine AS runner
WORKDIR /app/backend
ENV NODE_ENV=production
ENV PORT=4000
ENV HOST=0.0.0.0

RUN apk add --no-cache openssl libc6-compat tzdata

COPY backend/package*.json ./
COPY --from=backend-builder /app/backend/node_modules ./node_modules
COPY backend/prisma ./prisma

COPY --from=backend-builder /app/backend/dist ./dist
COPY --from=backend-builder /app/backend/scripts ./scripts
COPY --from=backend-builder /app/backend/tsconfig.json ./tsconfig.json
COPY --from=frontend-builder /app/frontend/dist /app/frontend/dist

RUN rm -rf ./node_modules/typescript ./node_modules/@types && \
    mkdir -p /app/backend/uploads && \
    chown -R node:node /app

USER node

EXPOSE 4000

HEALTHCHECK --interval=30s --timeout=5s --start-period=20s --retries=3 \
  CMD node -e "fetch('http://127.0.0.1:4000/api/v1/health').then(r => process.exit(r.ok ? 0 : 1)).catch(() => process.exit(1))"

CMD ["sh", "-c", "npx prisma migrate deploy && exec node dist/server.js"]
