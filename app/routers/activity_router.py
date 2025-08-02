from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.database.async_db import get_async_session
from app.services.activity_service import ActivityService
from app.schemas.schema import Activity as ActivitySchema
from app.api.api_key import get_api_key

router = APIRouter(prefix="/activities", tags=["activities"], dependencies=[Depends(get_api_key)])

@router.get("/", response_model=List[ActivitySchema])
async def list_activities(
    session: AsyncSession = Depends(get_async_session)
):
    return await ActivityService.list_all(session)
