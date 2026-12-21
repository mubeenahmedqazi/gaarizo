# syntax=docker/dockerfile:1
# Gaarizo BACKEND: Next.js API routes + Prisma. Runs migrations and seed, then serves /api on port 4000.

# ---------- Stage 1: dependencies ----------
FROM node:20-alpine AS deps
RUN apk add --no-cache libc6-compat openssl
WORKDIR /app
COPY package.json package-lock.json ./
COPY prisma ./prisma
RUN npm ci

# ---------- Stage 2: build ----------
FROM node:20-alpine AS builder
RUN apk add --no-cache libc6-compat openssl
WORKDIR /app
COPY --from=deps /app/node_modules ./node_modules
COPY . .
ENV NEXT_TELEMETRY_DISABLED=1
RUN npx prisma generate && npm run build
RUN node -p "require('./node_modules/prisma/package.json').version" > /prisma-version

# ---------- Stage 3: runtime ----------
FROM node:20-alpine AS runner
LABEL maintainer="Mubeen Ahmed" description="Gaarizo backend (REST API + Prisma)"
RUN apk add --no-cache openssl
WORKDIR /app
ENV NODE_ENV=production NEXT_TELEMETRY_DISABLED=1 HOSTNAME=0.0.0.0 PORT=4000

# Prisma CLI (same version as the project) for "prisma migrate deploy"
COPY --from=builder /prisma-version /tmp/prisma-version
RUN npm i -g prisma@$(cat /tmp/prisma-version) && rm /tmp/prisma-version

COPY --from=builder /app/.next/standalone ./
COPY --from=builder /app/.next/static ./.next/static
COPY --from=builder /app/public ./public
COPY --from=builder /app/prisma ./prisma
COPY --from=builder /app/node_modules/@prisma ./node_modules/@prisma
COPY --from=builder /app/node_modules/.prisma ./node_modules/.prisma
COPY --from=builder /app/node_modules/bcryptjs ./node_modules/bcryptjs

COPY docker-entrypoint.sh /usr/local/bin/docker-entrypoint.sh
RUN chmod +x /usr/local/bin/docker-entrypoint.sh \
    && addgroup -S nodejs && adduser -S nextjs -G nodejs \
    && chown -R nextjs:nodejs /app
USER nextjs
EXPOSE 4000
ENTRYPOINT ["docker-entrypoint.sh"]
