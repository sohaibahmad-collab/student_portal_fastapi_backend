from fastapi import FastAPI
from app.deps.database import engine, Base
from app.routers import api_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="FastAPI Postgres Backend")

origins = [
    "http://localhost:5173",   # React dev server
    "http://127.0.0.1:3000",
    # Add your deployed frontend domain here, e.g. "https://myfrontend.com"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,            # Allowed origins
    allow_credentials=True,           # Allow cookies, auth headers
    allow_methods=["*"],              # Allow all HTTP methods (GET, POST, PUT, DELETE)
    allow_headers=["*"],              # Allow all headers
)

app.include_router(api_router)

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
