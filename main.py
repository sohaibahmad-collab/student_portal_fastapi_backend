from fastapi import FastAPI
from app.deps.database import engine, Base
from app.routers import api_router

app = FastAPI(title="FastAPI Postgres Backend")

app.include_router(api_router)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
