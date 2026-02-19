from typing import Optional
from pydantic import BaseModel, EmailStr
import uuid

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenPayload(BaseModel):
    sub: Optional[str] = None

class Login(BaseModel):
    email: EmailStr
    password: str

class Register(BaseModel):
    email: EmailStr
    password: str
    name: str

class UserOut(BaseModel):
    id: uuid.UUID
    email: EmailStr
    name: str

    class Config:
        from_attributes = True


class UserMeOut(UserOut):
    """Current user with roles (for /auth/me)."""
    roles: list[str] = []

    class Config:
        from_attributes = True
