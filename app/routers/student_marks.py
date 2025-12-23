from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from app.schemas.student_marks import (
    StudentMarksCreate,
    StudentMarksOut,
    StudentMarksUpdate,
)
from app.controller.student_marks import StudentMarksService, get_student_marks_service
from app.deps.auth import get_current_user

router = APIRouter(prefix="/api/student", tags=["student_marks"], dependencies=[Depends(get_current_user)])


@router.post("/", response_model=StudentMarksOut)
async def create_marks(
    payload: StudentMarksCreate,
    service: StudentMarksService = Depends(get_student_marks_service),
):
    return await service.create(payload)


@router.get("/", response_model=List[StudentMarksOut])
async def list_marks(
    skip: int = 0,
    limit: int = 100,
    service: StudentMarksService = Depends(get_student_marks_service),
):
    return await service.list(skip=skip, limit=limit)


@router.get("/{mark_id}", response_model=StudentMarksOut)
async def get_mark(
    mark_id: int,
    service: StudentMarksService = Depends(get_student_marks_service),
):
    entry = await service.get(mark_id)
    if not entry:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found")
    return entry


@router.put("/{mark_id}", response_model=StudentMarksOut)
async def update_mark(
    mark_id: int,
    payload: StudentMarksUpdate,
    service: StudentMarksService = Depends(get_student_marks_service),
):
    patch = {k: v for k, v in payload.dict().items() if v is not None}
    entry = await service.update(mark_id, patch)
    if not entry:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found")
    return entry


@router.delete("/{mark_id}")
async def delete_mark(
    mark_id: int,
    service: StudentMarksService = Depends(get_student_marks_service),
):
    entry = await service.get(mark_id)
    if not entry:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found")
    await service.delete(mark_id)
    return {"ok": True}
