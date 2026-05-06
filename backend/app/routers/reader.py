import os
import uuid
from fastapi import APIRouter, Depends, HTTPException, Header, UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone

from app.database import get_db
from app.models.reader import Reader
from app.schemas.reader import ReaderCreate, ReaderUpdate, ReaderResponse, ReaderRegister, ReaderLogin, ReaderTokenResponse, PasswordChange, ReaderProfileUpdate
from app.schemas.borrow import BorrowResponse
from app.config import settings

router = APIRouter(prefix="/api/readers", tags=["读者管理"])
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


def create_token(card_no: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return jwt.encode(
        {"sub": card_no, "role": "reader", "exp": expire},
        settings.SECRET_KEY,
        algorithm="HS256"
    )


def get_current_reader(authorization: str = Header(None), db: Session = Depends(get_db)) -> Reader:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="未提供认证令牌")
    token = authorization[7:]
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
    except JWTError:
        raise HTTPException(status_code=401, detail="令牌无效或已过期")
    card_no = payload.get("sub")
    role = payload.get("role")
    if role != "reader" or not card_no:
        raise HTTPException(status_code=401, detail="令牌无效")
    reader = db.query(Reader).filter(Reader.card_no == card_no).first()
    if not reader or reader.status == 0:
        raise HTTPException(status_code=401, detail="账号不存在或已停用")
    return reader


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


@router.post("", response_model=ReaderResponse)
def create_reader(data: ReaderCreate, db: Session = Depends(get_db)):
    existing = db.query(Reader).filter(Reader.card_no == data.card_no).first()
    if existing:
        raise HTTPException(status_code=400, detail="借书证号已存在")
    reader_data = data.model_dump()
    reader_data["password_hash"] = pwd_context.hash("")  # 管理员创建的读者，密码留空占位
    reader = Reader(**reader_data)
    db.add(reader)
    db.commit()
    db.refresh(reader)
    return reader


@router.post("/register", response_model=ReaderResponse)
def register_reader(data: ReaderRegister, db: Session = Depends(get_db)):
    existing = db.query(Reader).filter(Reader.card_no == data.card_no).first()
    if existing:
        raise HTTPException(status_code=400, detail="借书证号已存在")
    reader_data = {
        "name": data.name,
        "card_no": data.card_no,
        "phone": data.phone,
        "email": data.email,
        "password_hash": pwd_context.hash(data.password),
    }
    reader = Reader(**reader_data)
    db.add(reader)
    db.commit()
    db.refresh(reader)
    return reader


@router.post("/login", response_model=ReaderTokenResponse)
def login_reader(data: ReaderLogin, db: Session = Depends(get_db)):
    reader = db.query(Reader).filter(Reader.card_no == data.card_no).first()
    if not reader or not pwd_context.verify(data.password, reader.password_hash):
        raise HTTPException(status_code=401, detail="借书证号或密码错误")
    if reader.status == 0:
        raise HTTPException(status_code=403, detail="该账号已被停用")
    token = create_token(reader.card_no)
    return ReaderTokenResponse(
        access_token=token,
        reader_id=reader.id,
        name=reader.name,
        card_no=reader.card_no,
        avatar=reader.avatar or "",
    )


@router.get("/me", response_model=ReaderResponse)
def get_my_info(reader: Reader = Depends(get_current_reader)):
    return reader


@router.get("/me/borrows", response_model=List[BorrowResponse])
def get_my_borrows(
    status: str = None,
    reader: Reader = Depends(get_current_reader),
    db: Session = Depends(get_db)
):
    base_sql = (
        "SELECT b.id, b.reader_id, b.book_id, b.borrow_date, b.due_date, "
        "b.return_date, b.status, r.name AS reader_name, bk.title AS book_title "
        "FROM borrow b "
        "JOIN reader r ON b.reader_id = r.id "
        "JOIN book bk ON b.book_id = bk.id "
        "WHERE b.reader_id = :reader_id"
    )
    params = {"reader_id": reader.id}
    if status:
        base_sql += " AND b.status = :status"
        params["status"] = status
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


@router.put("/me", response_model=ReaderResponse)
def update_my_profile(
    data: ReaderProfileUpdate,
    reader: Reader = Depends(get_current_reader),
    db: Session = Depends(get_db)
):
    for key, val in data.model_dump(exclude_unset=True).items():
        setattr(reader, key, val)
    db.commit()
    db.refresh(reader)
    return reader


@router.put("/me/password")
def change_my_password(
    data: PasswordChange,
    reader: Reader = Depends(get_current_reader),
    db: Session = Depends(get_db)
):
    if not pwd_context.verify(data.old_password, reader.password_hash):
        raise HTTPException(status_code=400, detail="旧密码错误")
    reader.password_hash = pwd_context.hash(data.new_password)
    db.commit()
    return {"message": "密码修改成功"}


UPLOADS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "uploads", "avatars")


@router.put("/me/avatar")
async def upload_reader_avatar(
    file: UploadFile = File(...),
    reader: Reader = Depends(get_current_reader),
    db: Session = Depends(get_db)
):
    ext = os.path.splitext(file.filename)[1] if file.filename else ".jpg"
    filename = f"{uuid.uuid4().hex}{ext}"
    os.makedirs(UPLOADS_DIR, exist_ok=True)
    filepath = os.path.join(UPLOADS_DIR, filename)
    content = await file.read()
    with open(filepath, "wb") as f:
        f.write(content)
    reader.avatar = filename
    db.commit()
    return {"avatar": filename}


@router.get("/{reader_id}", response_model=ReaderResponse)
def get_reader(reader_id: int, db: Session = Depends(get_db)):
    reader = db.query(Reader).filter(Reader.id == reader_id).first()
    if not reader:
        raise HTTPException(status_code=404, detail="读者不存在")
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
