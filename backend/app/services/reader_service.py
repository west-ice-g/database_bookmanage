from sqlalchemy.orm import Session
from sqlalchemy import text

from app.models.reader import Reader


def get_reader_by_id(db: Session, reader_id: int):
    return db.query(Reader).filter(Reader.id == reader_id).first()
