-- ========================================
-- 视图
-- ========================================

USE library_db;

-- 1. 当前借阅一览（读者 + 图书 + 日期）
CREATE OR REPLACE VIEW v_current_borrows AS
SELECT
  b.id        AS borrow_id,
  r.name      AS reader_name,
  r.card_no   AS card_no,
  bk.title    AS book_title,
  bk.isbn     AS isbn,
  b.borrow_date,
  b.due_date,
  DATEDIFF(CURRENT_DATE, b.due_date) AS overdue_days,
  b.status
FROM borrow b
JOIN reader r  ON b.reader_id = r.id
JOIN book bk   ON b.book_id = bk.id
WHERE b.status IN ('borrowed', 'overdue');

-- 2. 逾期读者列表
CREATE OR REPLACE VIEW v_overdue_readers AS
SELECT
  r.name      AS reader_name,
  r.card_no,
  r.phone,
  bk.title    AS book_title,
  b.borrow_date,
  b.due_date,
  DATEDIFF(CURRENT_DATE, b.due_date) AS overdue_days
FROM borrow b
JOIN reader r ON b.reader_id = r.id
JOIN book bk  ON b.book_id = bk.id
WHERE b.status = 'overdue' OR (b.status = 'borrowed' AND b.due_date < NOW());

-- 3. 图书库存概览
CREATE OR REPLACE VIEW v_book_stock AS
SELECT
  bk.id,
  bk.title,
  bk.author,
  c.name     AS category_name,
  bk.stock,
  bk.total,
  bk.total - bk.stock AS borrowed_count
FROM book bk
LEFT JOIN category c ON bk.category_id = c.id;

-- 4. 借阅统计（按分类）
CREATE OR REPLACE VIEW v_borrow_stats AS
SELECT
  c.name        AS category_name,
  COUNT(b.id)   AS borrow_count,
  COUNT(DISTINCT b.reader_id) AS borrower_count
FROM category c
LEFT JOIN book bk ON c.id = bk.category_id
LEFT JOIN borrow b ON bk.id = b.book_id
GROUP BY c.id;
