import os
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.config import settings
from app.database import get_db

app = FastAPI(title=settings.PROJECT_NAME, version=settings.VERSION)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 头像上传目录
uploads_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "uploads", "avatars")
os.makedirs(uploads_dir, exist_ok=True)
app.mount("/api/uploads", StaticFiles(directory=os.path.dirname(uploads_dir)), name="uploads")

from app.routers import reader, book, category, borrow, admin

app.include_router(reader.router)
app.include_router(book.router)
app.include_router(category.router)
app.include_router(borrow.router)
app.include_router(admin.router)


@app.get("/api/statistics/overview", tags=["统计"])
def get_overview(db: Session = Depends(get_db)):
    """首页仪表盘统计数据"""
    total_readers = db.execute(text("SELECT COUNT(*) FROM reader WHERE status=1")).scalar()
    total_books = db.execute(text("SELECT COUNT(*) FROM book")).scalar()
    total_borrowing = db.execute(
        text("SELECT COUNT(*) FROM borrow WHERE status IN ('borrowed','overdue')")
    ).scalar()
    total_returned = db.execute(
        text("SELECT COUNT(*) FROM borrow WHERE status='returned'")
    ).scalar()
    overdue_count = db.execute(
        text("SELECT COUNT(*) FROM borrow WHERE status='overdue' OR (status='borrowed' AND due_date < NOW())")
    ).scalar()
    hot_books = db.execute(text(
        "SELECT bk.title, COUNT(b.id) AS cnt FROM borrow b "
        "JOIN book bk ON b.book_id = bk.id "
        "GROUP BY bk.id ORDER BY cnt DESC LIMIT 5"
    )).fetchall()

    return {
        "total_readers": total_readers,
        "total_books": total_books,
        "total_borrowing": total_borrowing,
        "total_returned": total_returned,
        "overdue_count": overdue_count,
        "hot_books": [{"title": row.title, "count": row.cnt} for row in hot_books],
    }


@app.get("/")
def root():
    return {
        "message": "图书管理系统 API",
        "docs": "/docs",
        "version": settings.VERSION,
    }
