from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List, Optional

from app.database.models import Building

class BuildingService:

    @staticmethod
    async def get_by_id(session: AsyncSession, building_id: int) -> Optional[Building]:
        try:
            result = await session.execute(
                select(Building).where(Building.id == building_id)
            )
            return result.scalar_one_or_none()
        except Exception as e:
            raise RuntimeError(f"Ошибка при получении здания по id: {e}")

    @staticmethod
    async def list_all(session: AsyncSession) -> List[Building]:
        try:
            result = await session.execute(select(Building))
            return result.scalars().all()
        except Exception as e:
            raise RuntimeError(f"Ошибка при получении списка зданий: {e}")