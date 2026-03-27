from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings

engine = create_async_engine(settings.DATABASE_URL, echo=True)

AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

Base = declarative_base()

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

async def test_connection():
    try:
        async with engine.begin() as conn:
            result = await conn.execute(text("SELECT version()"))
            print(result.scalar_one())
    except Exception as e:
        print(f"Database connection failed: {e}")
        raise