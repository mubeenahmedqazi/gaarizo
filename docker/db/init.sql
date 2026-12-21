-- Runs once, only when the data volume is empty (first start).
-- Tables are created later by the backend with "prisma migrate deploy".
SET timezone = 'Asia/Karachi';
CREATE TABLE IF NOT EXISTS db_info (created_at TIMESTAMPTZ DEFAULT now(), note TEXT);
INSERT INTO db_info (note) VALUES ('Gaarizo database initialised');
