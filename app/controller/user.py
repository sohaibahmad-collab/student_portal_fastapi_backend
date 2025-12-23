import asyncio
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.user import User
from app.core.security import get_password_hash, verify_password
from typing import Optional
from fastapi import Depends
from app.deps.database import get_db

class UserService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_user_by_email(self, email: str) -> Optional[User]:
        q = await self.db.execute(select(User).where(User.email == email))
        return q.scalars().first()

    async def create_user(self, email: str, name: str, password: str) -> User:
        # run hashing off the event loop
        hashed = await asyncio.to_thread(get_password_hash, password)
        user = User(email=email, name=name, hashed_password=hashed)
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def authenticate_user(self, email: str, password: str) -> Optional[User]:
        user = await self.get_user_by_email(email)
        if not user:
            return None
        ok = await asyncio.to_thread(verify_password, password, user.hashed_password)
        if not ok:
            return None
        return user

    async def get_user(self, user_id: int) -> Optional[User]:
        q = await self.db.execute(select(User).where(User.id == user_id))
        return q.scalars().first()

def get_user_service(db: AsyncSession = Depends(get_db)) -> UserService:
    return UserService(db)
