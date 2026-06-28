import asyncio
from backend.models.database import engine, Base
from backend.models.users import User, RoleEnum
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

async def main():
    async with AsyncSession(engine) as session:
        result = await session.execute(select(User).where(User.username == "admin"))
        user = result.scalars().first()
        print(f"User: {user.username}, Role: {user.role}")

asyncio.run(main())
