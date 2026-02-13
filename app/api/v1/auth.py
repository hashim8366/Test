from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import create_access_token, hash_password, verify_password
from app.db.session import get_db
from app.models.core import User
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse
from app.schemas.common import MessageResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=MessageResponse)
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == payload.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(
        email=payload.email,
        phone=payload.phone,
        hashed_password=hash_password(payload.password),
        role=payload.role,
    )
    db.add(user)
    db.commit()
    return MessageResponse(message="User registered")


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == payload.email).first()
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return TokenResponse(access_token=create_access_token(user.email))


@router.post("/logout", response_model=MessageResponse)
def logout():
    return MessageResponse(message="Logged out")


@router.post("/refresh-token", response_model=TokenResponse)
def refresh_token():
    return TokenResponse(access_token=create_access_token("service-refresh"))


@router.post("/forgot-password", response_model=MessageResponse)
def forgot_password():
    return MessageResponse(message="Password reset link sent")


@router.post("/reset-password", response_model=MessageResponse)
def reset_password():
    return MessageResponse(message="Password has been reset")
