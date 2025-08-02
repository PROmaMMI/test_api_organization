from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, and_, func
from sqlalchemy.orm import selectinload
from typing import List, Optional
from app.services.activity_service import ActivityService
from app.database.models import Organization, Building, organization_activity

class OrganizationService:

    @staticmethod
    async def get_by_id(session: AsyncSession, org_id: int) -> Optional[Organization]:
        try:
            result = await session.execute(
                select(Organization)
                .options(
                    selectinload(Organization.phones),
                    selectinload(Organization.activities),
                    selectinload(Organization.building),
                )
                .where(Organization.id == org_id)
            )
            return result.scalar_one_or_none()
        except Exception as e:
            raise RuntimeError(f"Ошибка при получении организации по id: {e}")

    @staticmethod
    async def get_by_name(session: AsyncSession, name: str) -> List[Organization]:
        try:
            result = await session.execute(
                select(Organization)
                .options(
                    selectinload(Organization.phones),
                    selectinload(Organization.activities),
                    selectinload(Organization.building),
                )
                .where(Organization.name.ilike(f"%{name}%"))
            )
            return result.scalars().all()
        except Exception as e:
            raise RuntimeError(f"Ошибка при поиске организации по имени: {e}")

    @staticmethod
    async def get_by_building(session: AsyncSession, building_id: int) -> List[Organization]:
        try:
            result = await session.execute(
                select(Organization)
                .options(
                    selectinload(Organization.phones),
                    selectinload(Organization.activities),
                    selectinload(Organization.building),
                )
                .where(Organization.building_id == building_id)
            )
            return result.scalars().all()
        except Exception as e:
            raise RuntimeError(f"Ошибка при получении организаций по зданию: {e}")

    @staticmethod
    async def get_by_activity(session: AsyncSession, activity_id: int) -> List[Organization]:
        try:
            result = await session.execute(
                select(Organization)
                .join(organization_activity)
                .options(
                    selectinload(Organization.phones),
                    selectinload(Organization.activities),
                    selectinload(Organization.building),
                )
                .where(
                    organization_activity.c.activity_id == activity_id
                )
                .distinct()
            )
            return result.scalars().all()
        except Exception as e:
            raise RuntimeError(f"Ошибка при получении организаций по деятельности: {e}")

    @staticmethod
    async def get_by_activity_tree(session: AsyncSession, activity_id: int) -> List[Organization]:
        try:
            ids = await ActivityService.get_activity_tree_ids(session, activity_id)
            result = await session.execute(
                select(Organization)
                .join(organization_activity)
                .options(
                    selectinload(Organization.phones),
                    selectinload(Organization.activities),
                    selectinload(Organization.building),
                )
                .where(
                    organization_activity.c.activity_id.in_(ids) 
                )
                .distinct()
            )
            return result.scalars().all()
        except Exception as e:
            raise RuntimeError(f"Ошибка при получении организаций по дереву деятельностей: {e}")

    @staticmethod
    async def get_by_location_radius(
        session: AsyncSession,
        latitude: float,
        longitude: float,
        radius_km: float
    ) -> List[Organization]:
        try:
            earth_radius = 6371
            result = await session.execute(
                select(Organization)
                .join(Building)
                .options(
                    selectinload(Organization.phones),
                    selectinload(Organization.activities),
                    selectinload(Organization.building),
                )
                .where(
                    func.acos(
                        func.sin(func.radians(Building.latitude)) * func.sin(func.radians(latitude)) +
                        func.cos(func.radians(Building.latitude)) * func.cos(func.radians(latitude)) *
                        func.cos(func.radians(Building.longitude) - func.radians(longitude))
                    ) * earth_radius <= radius_km
                )
            )
            return result.scalars().all()
        except Exception as e:
            raise RuntimeError(f"Ошибка при поиске организаций по радиусу: {e}")

    @staticmethod
    async def get_by_location_bbox(
        session: AsyncSession,
        lat_min: float, lon_min: float,
        lat_max: float, lon_max: float
    ) -> List[Organization]:
        try:
            result = await session.execute(
                select(Organization)
                .join(Building)
                .options(
                    selectinload(Organization.phones),
                    selectinload(Organization.activities),
                    selectinload(Organization.building),
                )
                .where(
                    and_(
                        Building.latitude >= lat_min,
                        Building.latitude <= lat_max,
                        Building.longitude >= lon_min,
                        Building.longitude <= lon_max,
                    )
                )
            )
            return result.scalars().all()
        except Exception as e:
            raise RuntimeError(f"Ошибка при поиске организаций по прямоугольнику: {e}")

    @staticmethod
    async def list_all(session: AsyncSession) -> List[Organization]:
        try:
            result = await session.execute(
                select(Organization)
                .options(
                    selectinload(Organization.phones),
                    selectinload(Organization.activities),
                    selectinload(Organization.building),
                )
            )
            return result.scalars().all()
        except Exception as e:
            raise RuntimeError(f"Ошибка при получении списка организаций: {e}")