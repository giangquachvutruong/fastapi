from fastapi import FastAPI
from app.api import user
from app.core.database import engine, Base, test_connection

app = FastAPI(title="FastAPI PostgreSQL Example")

app.include_router(user.router)

@app.on_event("startup")
async def startup():
    # Test database connection
    await test_connection()
    
    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)