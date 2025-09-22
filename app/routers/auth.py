from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import timedelta
from app.schemas.user import UserCreate, Token,LoginRequest
from app.controller import user as crud_user
from app.deps.database import get_db
from app.core.security import create_access_token
from app.core.config import settings

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/register", response_model=UserCreate)
async def register_user(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    print("i am called")
    existing = await crud_user.get_user_by_email(db, payload.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = await crud_user.create_user(db, payload.email, payload.name, payload.password)
    # return created user (response_model is UserCreate here to match fields; you can change)
    return UserCreate(email=user.email, name=user.name, password="")  # don't return password

@router.post("/login", response_model=Token)
async def login_for_access_token(form_data:LoginRequest, db: AsyncSession = Depends(get_db)):
    user = await crud_user.authenticate_user(db, form_data.email, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token({"sub": str(user.id)}, expires_delta=access_token_expires)
    return {"access_token": token, "token_type": "bearer"}
