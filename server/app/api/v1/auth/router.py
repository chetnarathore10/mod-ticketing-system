from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import timedelta

from app.core.database import SessionLocal
from app.core import security
from app.core.config import settings
from app.models.users import User
from app.schemas.auth import Token, UserOut, UserMeOut, Register
from app.deps import get_db, get_current_user

router = APIRouter()

@router.post("/register", response_model=UserOut)
def register(user_in: Register, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == user_in.email).first()
    if user:
        raise HTTPException(
            status_code=400,
            detail="The user with this email already exists in the system.",
        )
    user = User(
        email=user_in.email,
        password_hash=security.get_password_hash(user_in.password),
        name=user_in.name,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.post("/login", response_model=Token)
def login(db: Session = Depends(get_db), form_data: OAuth2PasswordRequestForm = Depends()):
    print(f"DEBUG: Login attempt for username: {form_data.username}")
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user:
        print(f"DEBUG: User not found: {form_data.username}")
    if user and not security.verify_password(form_data.password, user.password_hash):
        print(f"DEBUG: Password mismatch for user: {form_data.username}")
        print(f"DEBUG: Received password length: {len(form_data.password)}")
    
    
    if not user or not security.verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    return {
        "access_token": security.create_access_token(
            user.id, expires_delta=access_token_expires
        ),
        "token_type": "bearer",
    }

@router.get("/me", response_model=UserMeOut)
def read_user_me(current_user: User = Depends(get_current_user)):
    return UserMeOut(
        id=current_user.id,
        email=current_user.email,
        name=current_user.name,
        roles=[r.name for r in current_user.roles],
    )

@router.post("/logout")
def logout():
    return {"message": "Successfully logged out"}

@router.post("/forgot-password")
def forgot_password(email: str):
    # Mock response
    return {"message": "If an account exists with this email, you will receive a reset link shortly."}
