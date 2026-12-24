
"""
Create database tables in Neon PostgreSQL.
"""

import asyncio

from app.db import engine, Base
from app.models import Event


async def create_tables():
    """Create all tables defined in SQLAlchemy models."""

    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    print("Tables created successfully!")


if __name__ == "__main__":
    asyncio.run(create_tables())
