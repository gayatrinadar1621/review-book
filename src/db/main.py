from sqlalchemy.ext.asyncio import create_async_engine
from src.config import Config
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio.session import AsyncSession

# define engine
engine = create_async_engine(
    url=Config.DATABASE_URL,
    echo=True
)

# create session
asyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

async def get_session():
    async with asyncSessionLocal() as session:
        yield session