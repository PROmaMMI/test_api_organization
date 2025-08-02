from typing import Optional, List
from pydantic import BaseModel, Field

class ActivityBase(BaseModel):
    """Базовая схема деятельности"""
    name: str = Field(..., example="Молочная продукция")
    parent_id: Optional[int] = Field(None, example=1)

class Activity(ActivityBase):
    """Схема деятельности с id"""
    id: int

    class Config:
        from_attributes = True

class BuildingBase(BaseModel):
    """Базовая схема здания"""
    address: str = Field(..., example="г. Москва, ул. Ленина 1, офис 3")
    latitude: float = Field(..., example=55.755826)
    longitude: float = Field(..., example=37.6173)

class Building(BuildingBase):
    """Схема здания с id"""
    id: int

    class Config:
        from_attributes = True

class Phone(BaseModel):
    """Схема телефонного номера организации"""
    number: str = Field(..., example="8-923-666-13-13")

class OrganizationBase(BaseModel):
    """Базовая схема организации"""
    name: str = Field(..., example="ООО 'Рога и Копыта'")
    building_id: int = Field(..., example=1)
    phones: List[Phone] = Field(default_factory=list)
    activity_ids: List[int] = Field(default_factory=list)

class Organization(OrganizationBase):
    """Схема организации с id"""
    id: int

    class Config:
        from_attributes = True

    @staticmethod
    def from_orm_with_activities(org):
        return Organization(
            id=org.id,
            name=org.name,
            building_id=org.building_id,
            phones=[Phone(number=p.number) for p in getattr(org, "phones", [])],
            activity_ids=[a.id for a in getattr(org, "activities", [])],
        )