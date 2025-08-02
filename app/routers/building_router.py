from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.database.async_db import get_async_session
from app.services.building_service import BuildingService
from app.schemas.schema import Building as BuildingSchema
from app.api.api_key import get_api_key

router = APIRouter(prefix="/buildings", tags=["buildings"], dependencies=[Depends(get_api_key)])

@router.get("/", response_model=List[BuildingSchema])
async def list_buildings(
    session: AsyncSession = Depends(get_async_session)
):
    return await BuildingService.list_all(session)

@router.get("/{building_id}", response_model=BuildingSchema)
async def get_building(
    building_id: int,
    session: AsyncSession = Depends(get_async_session)
):
    building = await BuildingService.get_by_id(session, building_id)
    if not building:
        raise HTTPException(status_code=404, detail="Building not found")
    return building