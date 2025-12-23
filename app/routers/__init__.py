from fastapi import APIRouter
from app.routers import auth, student_marks

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(student_marks.router)
