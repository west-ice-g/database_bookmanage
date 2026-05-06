from sqlalchemy import Column, Integer, String, Enum, DateTime, func

from app.database import Base


class Admin(Base):
    __tablename__ = "admin"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    avatar = Column(String(255), default="")
    role = Column(Enum("super", "normal"), default="normal")
    created_at = Column(DateTime, default=func.now())
