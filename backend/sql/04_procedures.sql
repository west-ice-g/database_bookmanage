-- ========================================
-- 存储过程
-- ========================================

USE library_db;

DELIMITER //

-- 1. 借书（自动检查并插入）
CREATE PROCEDURE sp_borrow_book(
  IN  p_reader_id   INT,
  IN  p_book_id     INT,
  OUT p_result      INT,
  OUT p_message     VARCHAR(200)
)
BEGIN
  DECLARE v_stock      INT;
  DECLARE v_current    INT;
  DECLARE v_max        INT;
  DECLARE EXIT HANDLER FOR SQLEXCEPTION
  BEGIN
    ROLLBACK;
    SET p_result = 0;
    SET p_message = '操作失败';
  END;

  START TRANSACTION;
    SET p_result = 1;
    SET p_message = '借阅成功';

    -- 检查图书是否存在且有库存
    SELECT stock INTO v_stock FROM book WHERE id = p_book_id FOR UPDATE;
    IF v_stock IS NULL THEN
      SET p_result = 0;
      SET p_message = '图书不存在';
      ROLLBACK;
    ELSEIF v_stock <= 0 THEN
      SET p_result = 0;
      SET p_message = '图书库存不足';
      ROLLBACK;
    END IF;

    -- 检查读者是否存在
    SELECT max_borrow INTO v_max FROM reader WHERE id = p_reader_id AND status = 1;
    IF v_max IS NULL THEN
      SET p_result = 0;
      SET p_message = '读者不存在或已停用';
      ROLLBACK;
    END IF;

    -- 检查借阅上限
    SELECT COUNT(*) INTO v_current FROM borrow
      WHERE reader_id = p_reader_id AND status IN ('borrowed','overdue');
    IF v_current >= v_max THEN
      SET p_result = 0;
      SET p_message = CONCAT('已达到最大借阅数量: ', v_max, ' 本');
      ROLLBACK;
    END IF;

    -- 插入借阅记录
    INSERT INTO borrow (reader_id, book_id, borrow_date, due_date, status)
      VALUES (p_reader_id, p_book_id, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY), 'borrowed');

    -- 扣减库存
    UPDATE book SET stock = stock - 1 WHERE id = p_book_id;

  COMMIT;
END //

-- 2. 还书
CREATE PROCEDURE sp_return_book(
  IN  p_borrow_id  INT,
  OUT p_result     INT,
  OUT p_message    VARCHAR(200)
)
BEGIN
  DECLARE v_status      VARCHAR(20);
  DECLARE v_return_date DATETIME;
  DECLARE v_book_id     INT;

  SELECT status, return_date, book_id
    INTO v_status, v_return_date, v_book_id
    FROM borrow WHERE id = p_borrow_id;

  IF v_status IS NULL THEN
    SET p_result = 0;
    SET p_message = '借阅记录不存在';
  ELSEIF v_status = 'returned' THEN
    SET p_result = 0;
    SET p_message = '该书已归还';
  ELSE
    UPDATE borrow SET status = 'returned', return_date = NOW() WHERE id = p_borrow_id;
    UPDATE book SET stock = stock + 1 WHERE id = v_book_id;
    SET p_result = 1;
    SET p_message = '还书成功';
  END IF;
END //

-- 3. 批量更新逾期状态
CREATE PROCEDURE sp_update_overdue()
BEGIN
  UPDATE borrow
    SET status = 'overdue'
    WHERE status = 'borrowed' AND due_date < NOW();
END //

-- 4. 统计读者借阅排行
CREATE PROCEDURE sp_borrow_rank(IN p_limit INT)
BEGIN
  SELECT r.name, r.card_no, COUNT(b.id) AS borrow_count
    FROM reader r
    LEFT JOIN borrow b ON r.id = b.reader_id
    GROUP BY r.id
    ORDER BY borrow_count DESC
    LIMIT p_limit;
END //

DELIMITER ;
