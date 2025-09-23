from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta
from app.schemas.user import UserCreate, Token, LoginRequest
from app.core.security import create_access_token
from app.core.config import settings
from app.controller.user import UserService, get_user_service

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/register", response_model=UserCreate)
async def register_user(payload: UserCreate, service: UserService = Depends(get_user_service)):
    print("i am called")
    existing = await service.get_user_by_email(payload.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = await service.create_user(payload.email, payload.name, payload.password)
    return UserCreate(email=user.email, name=user.name, password="")

@router.post("/login", response_model=Token)
async def login_for_access_token(form_data: LoginRequest, service: UserService = Depends(get_user_service)):
    print("login called")
    user = await service.authenticate_user(form_data.email, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token({"sub": str(user.id)}, expires_delta=access_token_expires)
    return {"access_token": token, "token_type": "bearer"}
