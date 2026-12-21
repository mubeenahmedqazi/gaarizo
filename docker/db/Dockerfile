# Gaarizo DATABASE: PostgreSQL 16 with a health check and an init script.
# The password is NOT baked into the image; it is passed at run time (compose .env / Kubernetes Secret).
FROM postgres:16-alpine
LABEL maintainer="Mubeen Ahmed" description="Gaarizo database (PostgreSQL 16)"
ENV POSTGRES_DB=gaarizo \
    POSTGRES_USER=gaarizo \
    PGDATA=/var/lib/postgresql/data/pgdata
COPY docker/db/init.sql /docker-entrypoint-initdb.d/01-init.sql
HEALTHCHECK --interval=5s --timeout=5s --retries=10 \
  CMD pg_isready -h 127.0.0.1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" || exit 1
EXPOSE 5432
