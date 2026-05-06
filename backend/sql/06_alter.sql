-- ========================================
-- 为已有 reader 表添加密码字段
-- ========================================
USE library_db;

ALTER TABLE reader
  ADD COLUMN password_hash VARCHAR(255) NOT NULL DEFAULT '' AFTER email;
