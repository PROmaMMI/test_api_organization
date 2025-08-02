from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from app.database.models import Activity

class ActivityService:

    @staticmethod
    async def get_activity_tree_ids(session: AsyncSession, root_id: int, max_depth: int = 3) -> List[int]:
        try:
            ids = set()
            to_visit = [(root_id, 0)]
            while to_visit:
                current_id, depth = to_visit.pop()
                if depth > max_depth:
                    continue
                ids.add(current_id)
                result = await session.execute(
                    select(Activity.id).where(Activity.parent_id == current_id)
                )
                children = [row[0] for row in result.all()]
                for child_id in children:
                    to_visit.append((child_id, depth + 1))
            return list(ids)
        except Exception as e:
            raise RuntimeError(f"Ошибка при получении дерева деятельностей: {e}")

    @staticmethod
    async def list_all(session: AsyncSession):
        try:
            result = await session.execute(select(Activity))
            return result.scalars().all()
        except Exception as e:
            raise RuntimeError(f"Ошибка при получении списка деятельностей: {e}")