import os
import uuid
from fastapi import APIRouter, Depends, HTTPException, Header, UploadFile, File
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone

from app.database import get_db
from app.models.admin import Admin
from app.schemas.admin import AdminLogin, TokenResponse, AdminMeResponse
from app.schemas.reader import PasswordChange
from app.config import settings

router = APIRouter(prefix="/api/admin", tags=["管理员"])
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")


def create_token(username: str, role: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return jwt.encode(
        {"sub": username, "role": role, "exp": expire},
        settings.SECRET_KEY,
        algorithm="HS256"
    )


def get_current_admin(authorization: str = Header(None), db: Session = Depends(get_db)) -> Admin:
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="未提供认证令牌")
    token = authorization[7:]
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
    except JWTError:
        raise HTTPException(status_code=401, detail="令牌无效或已过期")
    username = payload.get("sub")
    role = payload.get("role")
    if role == "reader" or not username:
        raise HTTPException(status_code=401, detail="令牌无效")
    admin = db.query(Admin).filter(Admin.username == username).first()
    if not admin:
        raise HTTPException(status_code=401, detail="账号不存在")
    return admin


@router.post("/login", response_model=TokenResponse)
def login(data: AdminLogin, db: Session = Depends(get_db)):
    admin = db.query(Admin).filter(Admin.username == data.username).first()
    if not admin or not pwd_context.verify(data.password, admin.password_hash):
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    token = create_token(admin.username, admin.role)
    return TokenResponse(
        access_token=token,
        username=admin.username,
        role=admin.role,
        avatar=admin.avatar or "",
    )


@router.get("/me", response_model=AdminMeResponse)
def get_admin_me(admin: Admin = Depends(get_current_admin)):
    return admin


@router.put("/me/password")
def change_admin_password(
    data: PasswordChange,
    admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    if not pwd_context.verify(data.old_password, admin.password_hash):
        raise HTTPException(status_code=400, detail="旧密码错误")
    admin.password_hash = pwd_context.hash(data.new_password)
    db.commit()
    return {"message": "密码修改成功"}


UPLOADS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "uploads", "avatars")


@router.put("/me/avatar")
async def upload_admin_avatar(
    file: UploadFile = File(...),
    admin: Admin = Depends(get_current_admin),
    db: Session = Depends(get_db)
):
    ext = os.path.splitext(file.filename)[1] if file.filename else ".jpg"
    filename = f"{uuid.uuid4().hex}{ext}"
    os.makedirs(UPLOADS_DIR, exist_ok=True)
    filepath = os.path.join(UPLOADS_DIR, filename)
    content = await file.read()
    with open(filepath, "wb") as f:
        f.write(content)
    admin.avatar = filename
    db.commit()
    return {"avatar": filename}
