from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from app.models.student_marks import StudentMarksEntry
from typing import List, Optional

async def create_marks(db: AsyncSession, mdata: dict) -> StudentMarksEntry:
    entry = StudentMarksEntry(**mdata)
    db.add(entry)
    await db.commit()
    await db.refresh(entry)
    return entry

async def get_marks(db: AsyncSession, skip: int = 0, limit: int = 100) -> List[StudentMarksEntry]:
    q = await db.execute(select(StudentMarksEntry).offset(skip).limit(limit))
    return q.scalars().all()

async def get_mark(db: AsyncSession, mark_id: int) -> Optional[StudentMarksEntry]:
    q = await db.execute(select(StudentMarksEntry).where(StudentMarksEntry.id == mark_id))
    return q.scalars().first()

async def update_mark(db: AsyncSession, mark_id: int, patch: dict) -> Optional[StudentMarksEntry]:
    await db.execute(update(StudentMarksEntry).where(StudentMarksEntry.id == mark_id).values(**patch))
    await db.commit()
    return await get_mark(db, mark_id)

async def delete_mark(db: AsyncSession, mark_id: int) -> bool:
    await db.execute(delete(StudentMarksEntry).where(StudentMarksEntry.id == mark_id))
    await db.commit()
    return True
