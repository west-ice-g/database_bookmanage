-- ========================================
-- 初始测试数据
-- ========================================

USE library_db;

-- 分类
INSERT INTO category (name, description) VALUES
('计算机科学', '计算机编程、算法、人工智能等'),
('文学小说', '中外文学、小说、散文'),
('外语学习', '英语、日语等外语学习'),
('自然科学', '数学、物理、化学等'),
('哲学历史', '哲学、历史、文化');

-- 读者
INSERT INTO reader (name, card_no, reader_type, max_borrow, phone, email) VALUES
('张三', 'S2024001', 'student', 5, '13800001001', 'zhangsan@example.com'),
('李四', 'S2024002', 'student', 5, '13800001002', 'lisi@example.com'),
('王五', 'T2024001', 'teacher', 10, '13800001003', 'wangwu@example.com');

-- 图书
INSERT INTO book (isbn, title, author, publisher, category_id, stock, total, location) VALUES
('978-7-111-61234-1', '深入理解计算机系统', 'Randal E. Bryant', '机械工业出版社', 1, 5, 5, 'A-01-01'),
('978-7-302-34567-2', '数据库系统概论', '王珊', '高等教育出版社', 1, 3, 3, 'A-01-02'),
('978-7-115-45678-3', 'Python编程从入门到实践', 'Eric Matthes', '人民邮电出版社', 1, 4, 5, 'A-02-01'),
('978-7-02-12345-4', '围城', '钱钟书', '人民文学出版社', 2, 2, 3, 'B-01-01'),
('978-7-5321-6789-5', '活着', '余华', '上海文艺出版社', 2, 3, 3, 'B-01-02'),
('978-7-5600-1234-6', '新概念英语1', '亚历山大', '外语教学与研究出版社', 3, 6, 6, 'C-01-01'),
('978-7-111-78901-7', '算法导论', 'Thomas H. Cormen', '机械工业出版社', 1, 2, 3, 'A-01-03');

-- 管理员 (密码: admin123, 用 passlib 生成)
INSERT INTO admin (username, password_hash, role) VALUES
('admin', '$pbkdf2-sha256$29000$OudcC8H4H4OQknIu5by3tg$5DKmWKcSclz9o/N7S0/iRKy2K2tDSzwrMxSCNkmBLVk', 'super');
