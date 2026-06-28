import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from backend.models.database import engine, Base
from backend.models.users import User, RoleEnum
from backend.core.security import get_password_hash
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

async def init_db():
    async with engine.begin() as conn:
        # Create all tables (in a real app you'd use Alembic)
        await conn.run_sync(Base.metadata.create_all)
        
    async with AsyncSession(engine) as session:
        # Seed default admin if it doesn't exist
        result = await session.execute(select(User).where(User.username == "admin"))
        user = result.scalars().first()
        if not user:
            logger.info("Seeding default admin user...")
            admin_user = User(
                username="admin",
                hashed_password=get_password_hash("admin123"),
                role=RoleEnum.ADMINISTRATOR
            )
            session.add(admin_user)
            await session.commit()
            logger.info("Default admin user created.")

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting up SwarmOps backend...")
    await init_db()
    yield
    # Shutdown
    logger.info("Shutting down SwarmOps backend...")

app = FastAPI(title="SwarmOps API", lifespan=lifespan)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Adjust in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
async def health_check():
    return {"status": "ok"}

from backend.routers import auth
app.include_router(auth.router)

from backend.routers import websocket
app.include_router(websocket.router)

from backend.routers import fleet
app.include_router(fleet.router)

from backend.routers import analytics
app.include_router(analytics.router)
