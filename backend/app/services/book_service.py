from sqlalchemy.orm import Session
from sqlalchemy import text

from app.models.book import Book


def get_book_by_id(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()
