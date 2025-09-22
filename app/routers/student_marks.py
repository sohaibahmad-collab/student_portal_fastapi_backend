from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.student_marks import (
    StudentMarksCreate,
    StudentMarksOut,
    StudentMarksUpdate,
)
from app.controller import student_marks as crud_marks
from app.deps.database import get_db
from app.deps.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/marks", tags=["student_marks"])


@router.post("/", response_model=StudentMarksOut)
async def create_marks(
    payload: StudentMarksCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    entry = await crud_marks.create_marks(db, payload.dict(), current_user.id)
    return entry


@router.get("/", response_model=List[StudentMarksOut])
async def list_marks(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return await crud_marks.get_marks(db, current_user.id, skip=skip, limit=limit)


@router.get("/{mark_id}", response_model=StudentMarksOut)
async def get_mark(
    mark_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    entry = await crud_marks.get_mark(db, mark_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
    return entry


@router.patch("/{mark_id}", response_model=StudentMarksOut)
async def update_mark(
    mark_id: int,
    payload: StudentMarksUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    patch = {k: v for k, v in payload.dict().items() if v is not None}
    entry = await crud_marks.update_mark(db, mark_id, patch)
    if not entry:
        raise HTTPException(status_code=404, detail="Not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")
    return entry


@router.delete("/{mark_id}")
async def delete_mark(
    mark_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    entry = await crud_marks.get_mark(db, mark_id)
    if not entry:
        raise HTTPException(status_code=404, detail="Not found")
    if entry.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Forbidden")

    await crud_marks.delete_mark(db, mark_id)
    return {"ok": True}
