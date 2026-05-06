-- ========================================
-- 为已有表添加头像字段
-- ========================================
USE library_db;

ALTER TABLE reader ADD COLUMN avatar VARCHAR(255) NOT NULL DEFAULT '' AFTER password_hash;
ALTER TABLE admin  ADD COLUMN avatar VARCHAR(255) NOT NULL DEFAULT '' AFTER password_hash;
