from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import datetime


class ReaderBase(BaseModel):
    name: str
    card_no: str
    reader_type: str = "student"
    max_borrow: int = 5
    phone: Optional[str] = None
    email: Optional[str] = None


class ReaderCreate(ReaderBase):
    pass


class ReaderUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    status: Optional[int] = None


class ReaderResponse(ReaderBase):
    id: int
    avatar: str = ""
    status: int
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class ReaderRegister(BaseModel):
    name: str
    card_no: str
    password: str
    confirm_password: str
    phone: Optional[str] = None
    email: Optional[str] = None

    @field_validator("confirm_password")
    @classmethod
    def passwords_match(cls, v, info):
        if "password" in info.data and v != info.data["password"]:
            raise ValueError("两次输入的密码不一致")
        return v


class ReaderLogin(BaseModel):
    card_no: str
    password: str


class ReaderTokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    reader_id: int
    name: str
    card_no: str
    avatar: str = ""


class PasswordChange(BaseModel):
    old_password: str
    new_password: str
    confirm_password: str

    @field_validator("confirm_password")
    @classmethod
    def passwords_match(cls, v, info):
        if "new_password" in info.data and v != info.data["new_password"]:
            raise ValueError("两次输入的新密码不一致")
        return v


class ReaderProfileUpdate(BaseModel):
    phone: Optional[str] = None
    email: Optional[str] = None
