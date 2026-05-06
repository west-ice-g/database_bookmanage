from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta, timezone

from app.database import get_db
from app.models.admin import Admin
from app.schemas.admin import AdminLogin, TokenResponse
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


@router.post("/login", response_model=TokenResponse)
def login(data: AdminLogin, db: Session = Depends(get_db)):
    admin = db.query(Admin).filter(Admin.username == data.username).first()
    if not admin or not pwd_context.verify(data.password, admin.password_hash):
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    token = create_token(admin.username, admin.role)
    return TokenResponse(
        access_token=token,
        username=admin.username,
        role=admin.role
    )
