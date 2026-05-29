from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List

from app.database import get_db
from app.models.book import Book
from app.schemas.book import BookCreate, BookUpdate, BookResponse

router = APIRouter(prefix="/api/books", tags=["图书管理"])


@router.get("", response_model=List[BookResponse])
def list_books(
    keyword: str = "",
    category_id: int = None,
    db: Session = Depends(get_db)
):
    """使用视图查询图书库存概览"""
    if keyword:
        sql = text(
            "SELECT bk.*, c.name AS category_name FROM book bk "
            "LEFT JOIN category c ON bk.category_id = c.id "
            "WHERE bk.title LIKE :kw OR bk.author LIKE :kw OR bk.isbn LIKE :kw"
        )
        rows = db.execute(sql, {"kw": f"%{keyword}%"}).fetchall()
    else:
        sql = text(
            "SELECT bk.*, c.name AS category_name FROM book bk "
            "LEFT JOIN category c ON bk.category_id = c.id"
        )
        rows = db.execute(sql).fetchall()

    result = []
    for row in rows:
        result.append(BookResponse(
            id=row.id, isbn=row.isbn, title=row.title, author=row.author,
            publisher=row.publisher, category_id=row.category_id,
            stock=row.stock, total=row.total, location=row.location,
            created_at=row.created_at, category_name=row.category_name
        ))
    return result


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="图书不存在")
    return book


@router.post("", response_model=BookResponse)
def create_book(data: BookCreate, db: Session = Depends(get_db)):
    existing = db.query(Book).filter(Book.isbn == data.isbn).first()
    if existing:
        raise HTTPException(status_code=400, detail="ISBN已存在")
    book = Book(**data.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


@router.put("/{book_id}", response_model=BookResponse)
def update_book(book_id: int, data: BookUpdate, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="图书不存在")
    for key, val in data.model_dump(exclude_unset=True).items():
        setattr(book, key, val)
    db.commit()
    db.refresh(book)
    return book


@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="图书不存在")

    has_active = db.execute(
        text("SELECT COUNT(*) FROM borrow WHERE book_id = :bid AND status IN ('borrowed','overdue') FOR UPDATE"),
        {"bid": book_id}
    ).scalar()

    if has_active:
        raise HTTPException(status_code=400, detail="该图书尚有未归还记录，无法删除")

    db.execute(text("DELETE FROM borrow WHERE book_id = :bid"), {"bid": book_id})
    db.delete(book)
    db.commit()
    return {"message": "图书已删除"}
