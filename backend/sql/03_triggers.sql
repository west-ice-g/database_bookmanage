-- ========================================
-- 触发器
-- ========================================

USE library_db;

DELIMITER //

-- 1. 借书前检查：库存必须 > 0
CREATE TRIGGER trg_borrow_check_stock
BEFORE INSERT ON borrow
FOR EACH ROW
BEGIN
  DECLARE v_stock INT;
  SELECT stock INTO v_stock FROM book WHERE id = NEW.book_id;
  IF v_stock <= 0 THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = '图书库存不足，无法借阅';
  END IF;
END //

-- 2. 借书前检查：读者借阅数量不能超过上限
CREATE TRIGGER trg_borrow_check_limit
BEFORE INSERT ON borrow
FOR EACH ROW
BEGIN
  DECLARE v_current INT;
  DECLARE v_max     INT;
  SELECT COUNT(*) INTO v_current FROM borrow
    WHERE reader_id = NEW.reader_id AND status IN ('borrowed','overdue');
  SELECT max_borrow INTO v_max FROM reader WHERE id = NEW.reader_id;
  IF v_current >= v_max THEN
    SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT = '已达到最大借阅数量';
  END IF;
END //

-- 3. 借书后：库存 - 1
CREATE TRIGGER trg_borrow_reduce_stock
AFTER INSERT ON borrow
FOR EACH ROW
BEGIN
  UPDATE book SET stock = stock - 1 WHERE id = NEW.book_id;
END //

-- 4. 还书后：库存 + 1
CREATE TRIGGER trg_return_add_stock
AFTER UPDATE ON borrow
FOR EACH ROW
BEGIN
  IF NEW.return_date IS NOT NULL AND OLD.return_date IS NULL THEN
    UPDATE book SET stock = stock + 1 WHERE id = NEW.book_id;
  END IF;
END //

-- 5. 插入借阅记录时自动设置 due_date = borrow_date + 30天
CREATE TRIGGER trg_borrow_set_due_date
BEFORE INSERT ON borrow
FOR EACH ROW
BEGIN
  IF NEW.due_date IS NULL THEN
    SET NEW.due_date = DATE_ADD(NEW.borrow_date, INTERVAL 30 DAY);
  END IF;
END //

DELIMITER ;
