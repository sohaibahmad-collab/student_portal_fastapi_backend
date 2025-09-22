from fastapi import FastAPI
from app.deps.database import engine, Base
import app.models  # ensure models are imported
from app.routers import auth, student_marks

app = FastAPI(title="FastAPI Postgres Backend")

app.include_router(auth.router)
app.include_router(student_marks.router)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
