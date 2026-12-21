-- Runs once, only when the data volume is empty (first start).
-- Sets the database time zone. It must NOT create any tables: the backend creates
-- all tables itself with "prisma migrate deploy", which needs an empty schema.
DO $$
BEGIN
  EXECUTE format('ALTER DATABASE %I SET timezone TO %L', current_database(), 'Asia/Karachi');
END
$$;
