-- ========================================
-- 图书管理系统 DDL 建表脚本
-- MySQL 8.0
-- ========================================

CREATE DATABASE IF NOT EXISTS library_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE library_db;

-- 1. 图书分类表
CREATE TABLE IF NOT EXISTS category (
  id          INT AUTO_INCREMENT PRIMARY KEY,
  name        VARCHAR(50)  NOT NULL UNIQUE,
  description VARCHAR(200)
) ENGINE=InnoDB;

-- 2. 读者表
CREATE TABLE IF NOT EXISTS reader (
  id          INT AUTO_INCREMENT PRIMARY KEY,
  name        VARCHAR(50)  NOT NULL,
  card_no     VARCHAR(20)  NOT NULL UNIQUE,
  reader_type ENUM('student','teacher') NOT NULL DEFAULT 'student',
  max_borrow  INT          DEFAULT 5,
  phone       VARCHAR(20),
  email          VARCHAR(100),
  password_hash  VARCHAR(255) NOT NULL,
  avatar         VARCHAR(255) NOT NULL DEFAULT '',
  status         TINYINT      DEFAULT 1,
  created_at  DATETIME     DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 3. 图书表
CREATE TABLE IF NOT EXISTS book (
  id          INT AUTO_INCREMENT PRIMARY KEY,
  isbn        VARCHAR(20)  NOT NULL UNIQUE,
  title       VARCHAR(200) NOT NULL,
  author      VARCHAR(100) NOT NULL,
  publisher   VARCHAR(100),
  category_id INT,
  stock       INT          DEFAULT 0,
  total       INT          DEFAULT 0,
  location    VARCHAR(50),
  created_at  DATETIME     DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (category_id) REFERENCES category(id)
) ENGINE=InnoDB;

-- 4. 借阅记录表（核心业务表）
CREATE TABLE IF NOT EXISTS borrow (
  id          INT AUTO_INCREMENT PRIMARY KEY,
  reader_id   INT          NOT NULL,
  book_id     INT          NOT NULL,
  borrow_date DATETIME     NOT NULL,
  due_date    DATETIME     NOT NULL,
  return_date DATETIME     NULL,
  status      ENUM('borrowed','returned','overdue') DEFAULT 'borrowed',
  FOREIGN KEY (reader_id) REFERENCES reader(id),
  FOREIGN KEY (book_id)   REFERENCES book(id)
) ENGINE=InnoDB;

-- 5. 管理员表
CREATE TABLE IF NOT EXISTS admin (
  id            INT AUTO_INCREMENT PRIMARY KEY,
  username      VARCHAR(50)  NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  avatar        VARCHAR(255) NOT NULL DEFAULT '',
  role          ENUM('super','normal') DEFAULT 'normal',
  created_at    DATETIME     DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 索引优化
CREATE INDEX idx_reader_card_no ON reader(card_no);
CREATE INDEX idx_book_isbn       ON book(isbn);
CREATE INDEX idx_book_title      ON book(title);
CREATE INDEX idx_borrow_status   ON borrow(status);
CREATE INDEX idx_borrow_date     ON borrow(borrow_date);
CREATE INDEX idx_borrow_reader   ON borrow(reader_id);
CREATE INDEX idx_borrow_book     ON borrow(book_id);
