from sqlalchemy import Column, Integer, String, Enum, DateTime, func

from app.database import Base


class Reader(Base):
    __tablename__ = "reader"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), nullable=False)
    card_no = Column(String(20), unique=True, nullable=False)
    reader_type = Column(Enum("student", "teacher"), default="student")
    max_borrow = Column(Integer, default=5)
    phone = Column(String(20))
    email = Column(String(100))
    password_hash = Column(String(255), nullable=False)
    avatar = Column(String(255), default="")
    status = Column(Integer, default=1)
    created_at = Column(DateTime, default=func.now())
