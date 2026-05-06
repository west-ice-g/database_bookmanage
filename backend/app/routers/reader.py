from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.reader import Reader
from app.schemas.reader import ReaderCreate, ReaderUpdate, ReaderResponse

router = APIRouter(prefix="/api/readers", tags=["读者管理"])


@router.get("", response_model=List[ReaderResponse])
def list_readers(
    keyword: str = "",
    status: int = None,
    db: Session = Depends(get_db)
):
    q = db.query(Reader)
    if keyword:
        q = q.filter(
            Reader.name.contains(keyword) | Reader.card_no.contains(keyword)
        )
    if status is not None:
        q = q.filter(Reader.status == status)
    return q.all()


@router.get("/{reader_id}", response_model=ReaderResponse)
def get_reader(reader_id: int, db: Session = Depends(get_db)):
    reader = db.query(Reader).filter(Reader.id == reader_id).first()
    if not reader:
        raise HTTPException(status_code=404, detail="读者不存在")
    return reader


@router.post("", response_model=ReaderResponse)
def create_reader(data: ReaderCreate, db: Session = Depends(get_db)):
    existing = db.query(Reader).filter(Reader.card_no == data.card_no).first()
    if existing:
        raise HTTPException(status_code=400, detail="借书证号已存在")
    reader = Reader(**data.model_dump())
    db.add(reader)
    db.commit()
    db.refresh(reader)
    return reader


@router.put("/{reader_id}", response_model=ReaderResponse)
def update_reader(reader_id: int, data: ReaderUpdate, db: Session = Depends(get_db)):
    reader = db.query(Reader).filter(Reader.id == reader_id).first()
    if not reader:
        raise HTTPException(status_code=404, detail="读者不存在")
    for key, val in data.model_dump(exclude_unset=True).items():
        setattr(reader, key, val)
    db.commit()
    db.refresh(reader)
    return reader


@router.delete("/{reader_id}")
def delete_reader(reader_id: int, db: Session = Depends(get_db)):
    reader = db.query(Reader).filter(Reader.id == reader_id).first()
    if not reader:
        raise HTTPException(status_code=404, detail="读者不存在")
    reader.status = 0
    db.commit()
    return {"message": "读者已停用"}
