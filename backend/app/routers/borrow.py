from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List, Optional

from app.database import get_db
from app.schemas.borrow import BorrowCreate, BorrowResponse
from app.services.borrow_service import borrow_book, return_book

router = APIRouter(prefix="/api/borrows", tags=["借阅管理"])


@router.get("", response_model=List[BorrowResponse])
def list_borrows(
    status: Optional[str] = None,
    reader_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """使用视图查询借阅记录"""
    base_sql = (
        "SELECT b.id, b.reader_id, b.book_id, b.borrow_date, b.due_date, "
        "b.return_date, b.status, r.name AS reader_name, bk.title AS book_title "
        "FROM borrow b "
        "JOIN reader r ON b.reader_id = r.id "
        "JOIN book bk ON b.book_id = bk.id "
        "WHERE 1=1"
    )
    params = {}
    if status:
        base_sql += " AND b.status = :status"
        params["status"] = status
    if reader_id:
        base_sql += " AND b.reader_id = :reader_id"
        params["reader_id"] = reader_id
    base_sql += " ORDER BY b.borrow_date DESC"

    rows = db.execute(text(base_sql), params).fetchall()
    return [
        BorrowResponse(
            id=row.id, reader_id=row.reader_id, book_id=row.book_id,
            borrow_date=row.borrow_date, due_date=row.due_date,
            return_date=row.return_date, status=row.status,
            reader_name=row.reader_name, book_title=row.book_title
        )
        for row in rows
    ]


@router.post("")
def create_borrow(data: BorrowCreate, db: Session = Depends(get_db)):
    result = borrow_book(db, data.reader_id, data.book_id)
    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    return result


@router.put("/{borrow_id}/return")
def do_return(borrow_id: int, db: Session = Depends(get_db)):
    result = return_book(db, borrow_id)
    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    return result
