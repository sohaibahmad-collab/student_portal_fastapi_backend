from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from app.models.student_marks import StudentMarksEntry
from typing import List, Optional
from fastapi import Depends
from app.deps.database import get_db
from app.schemas.student_marks import StudentMarksCreate, StudentMarksUpdate

class StudentMarksService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create(self, payload: StudentMarksCreate) -> StudentMarksEntry:
        entry = StudentMarksEntry(**payload.dict())
        self.db.add(entry)
        await self.db.commit()
        await self.db.refresh(entry)
        return entry

    async def list(self, skip: int = 0, limit: int = 100) -> List[StudentMarksEntry]:
        q = await self.db.execute(select(StudentMarksEntry).offset(skip).limit(limit))
        return q.scalars().all()

    async def get(self, mark_id: int) -> Optional[StudentMarksEntry]:
        q = await self.db.execute(select(StudentMarksEntry).where(StudentMarksEntry.id == mark_id))
        return q.scalars().first()

    async def update(self, mark_id: int, patch: dict) -> Optional[StudentMarksEntry]:
        await self.db.execute(update(StudentMarksEntry).where(StudentMarksEntry.id == mark_id).values(**patch))
        await self.db.commit()
        return await self.get(mark_id)

    async def delete(self, mark_id: int) -> bool:
        await self.db.execute(delete(StudentMarksEntry).where(StudentMarksEntry.id == mark_id))
        await self.db.commit()
        return True

def get_student_marks_service(db: AsyncSession = Depends(get_db)) -> StudentMarksService:
    return StudentMarksService(db)
