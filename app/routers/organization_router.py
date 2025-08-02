from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.database.async_db import get_async_session
from app.services.organization_service import OrganizationService
from app.schemas.schema import Organization as OrganizationSchema
from app.api.api_key import get_api_key

router = APIRouter(prefix="/organizations", tags=["organizations"], dependencies=[Depends(get_api_key)])

@router.get("/", response_model=List[OrganizationSchema])
async def list_organizations(
    session: AsyncSession = Depends(get_async_session)
):
    orgs = await OrganizationService.list_all(session)
    return [OrganizationSchema.from_orm_with_activities(org) for org in orgs]

@router.get("/{org_id}", response_model=OrganizationSchema)
async def get_organization(
    org_id: int,
    session: AsyncSession = Depends(get_async_session)
):
    org = await OrganizationService.get_by_id(session, org_id)
    if not org:
        raise HTTPException(status_code=404, detail="Organization not found")
    return OrganizationSchema.from_orm_with_activities(org)

@router.get("/by_building/{building_id}", response_model=List[OrganizationSchema])
async def get_organizations_by_building(
    building_id: int,
    session: AsyncSession = Depends(get_async_session)
):
    orgs = await OrganizationService.get_by_building(session, building_id)
    return [OrganizationSchema.from_orm_with_activities(org) for org in orgs]

@router.get("/by_activity/{activity_id}", response_model=List[OrganizationSchema])
async def get_organizations_by_activity(
    activity_id: int,
    session: AsyncSession = Depends(get_async_session)
):
    orgs = await OrganizationService.get_by_activity(session, activity_id)
    return [OrganizationSchema.from_orm_with_activities(org) for org in orgs]

@router.get("/by_activity_tree/{activity_id}", response_model=List[OrganizationSchema])
async def get_organizations_by_activity_tree(
    activity_id: int,
    session: AsyncSession = Depends(get_async_session)
):
    orgs = await OrganizationService.get_by_activity_tree(session, activity_id)
    return [OrganizationSchema.from_orm_with_activities(org) for org in orgs]

@router.get("/search/", response_model=List[OrganizationSchema])
async def search_organizations(
    name: str = Query(..., example="Рога"),
    session: AsyncSession = Depends(get_async_session)
):
    orgs = await OrganizationService.get_by_name(session, name)
    return [OrganizationSchema.from_orm_with_activities(org) for org in orgs]

@router.get("/by_location/radius", response_model=List[OrganizationSchema])
async def get_organizations_by_radius(
    latitude: float = Query(..., example=55.755826),
    longitude: float = Query(..., example=37.6173),
    radius_km: float = Query(..., example=10),
    session: AsyncSession = Depends(get_async_session)
):
    orgs = await OrganizationService.get_by_location_radius(session, latitude, longitude, radius_km)
    return [OrganizationSchema.from_orm_with_activities(org) for org in orgs]

@router.get("/by_location/box", response_model=List[OrganizationSchema])
async def get_organizations_by_bbox(
    lat_min: float,
    lon_min: float,
    lat_max: float,
    lon_max: float,
    session: AsyncSession = Depends(get_async_session)
):
    orgs = await OrganizationService.get_by_location_bbox(session, lat_min, lon_min, lat_max, lon_max)
    return [OrganizationSchema.from_orm_with_activities(org) for org in orgs]