# 图书管理系统

数据库课设项目，基于 MySQL 8.0 + Python (FastAPI) + Vue3 (Element Plus)。

## 技术栈

| 层级 | 技术 |
|------|------|
| 数据库 | MySQL 8.0 |
| 后端 | Python 3.9+, FastAPI, SQLAlchemy, PyMySQL |
| 前端 | Vue 3, Element Plus, Axios, Vite |

## 项目结构

```
database_project/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI 入口
│   │   ├── config.py            # 数据库配置
│   │   ├── database.py          # SQLAlchemy 引擎
│   │   ├── models/              # ORM 模型 (5张表)
│   │   ├── schemas/             # Pydantic 校验
│   │   ├── routers/             # API 路由
│   │   └── services/            # 业务逻辑
│   ├── sql/
│   │   ├── 01_ddl.sql           # 建表
│   │   ├── 02_data.sql          # 测试数据
│   │   ├── 03_triggers.sql      # 触发器
│   │   ├── 04_procedures.sql    # 存储过程
│   │   └── 05_views.sql         # 视图
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── api/                 # API 封装
    │   ├── views/               # 页面组件
    │   └── router/              # 路由
    └── package.json
```

## 快速开始

### 1. 数据库初始化

用 MySQL 客户端连接数据库，依次执行 sql/ 目录下的脚本：

```bash
mysql -u root -p < backend/sql/01_ddl.sql
mysql -u root -p < backend/sql/02_data.sql
mysql -u root -p < backend/sql/03_triggers.sql
mysql -u root -p < backend/sql/04_procedures.sql
mysql -u root -p < backend/sql/05_views.sql
```

### 2. 配置数据库连接

修改 `backend/app/config.py` 中的数据库连接参数（如密码、端口），或通过环境变量设置：

```bash
export MYSQL_HOST=localhost
export MYSQL_PORT=3306
export MYSQL_USER=root
export MYSQL_PASSWORD=root
export MYSQL_DATABASE=library_db
```

### 3. 启动后端

```bash
cd backend
pip install -r requirements.txt
python run.py
```

访问 http://localhost:8000/docs 查看 Swagger API 文档。

### 4. 启动前端

```bash
cd frontend
npm install
npm run dev
```

访问 http://localhost:5173，使用 `admin / admin123` 登录。

## 系统功能

- **首页仪表盘**: 读者总数、藏书总量、借出数量、逾期数量、热门图书排行
- **图书管理**: 图书增删改查、按书名/作者/ISBN搜索
- **读者管理**: 读者增删改查、学生/教师分类、借阅上限
- **借阅管理**: 借书/还书操作、状态筛选（借出/已还/逾期）
- **登录鉴权**: JWT 认证

## 数据库加分项

- **触发器**: 借书库存检查、读者上限检查、自动扣减/恢复库存、自动计算应还日期
- **存储过程**: sp_borrow_book（借书事务）、sp_return_book（还书）、sp_update_overdue（批量逾期更新）、sp_borrow_rank（借阅排行）
- **视图**: v_current_borrows（当前借阅一览）、v_overdue_readers（逾期列表）、v_book_stock（库存概览）、v_borrow_stats（分类统计）
- **索引**: card_no, isbn, title, status, borrow_date
