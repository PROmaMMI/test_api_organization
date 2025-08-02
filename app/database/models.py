from sqlalchemy.orm import (
    Mapped, mapped_column, relationship
)
from sqlalchemy import (
    String, Integer, Float, ForeignKey, Table, UniqueConstraint
)

from app.database.async_db import Base

from sqlalchemy import Column

organization_activity = Table(
    "organization_activity",
    Base.metadata,
    Column("organization_id", Integer, ForeignKey("organization.id", ondelete="CASCADE"), primary_key=True),
    Column("activity_id", Integer, ForeignKey("activity.id", ondelete="CASCADE"), primary_key=True),
    UniqueConstraint("organization_id", "activity_id"),
)

class Activity(Base):
    __tablename__ = "activity"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    parent_id: Mapped[int | None] = mapped_column(ForeignKey("activity.id", ondelete="SET NULL"), nullable=True)

    parent: Mapped["Activity | None"] = relationship("Activity", remote_side=[id], backref="children")
    organizations: Mapped[list["Organization"]] = relationship(
        "Organization",
        secondary=organization_activity,
        back_populates="activities"
    )

    def __repr__(self):
        return f"<Activity(id={self.id}, name='{self.name}')>"

class Building(Base):
    __tablename__ = "building"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    address: Mapped[str] = mapped_column(String, nullable=False)
    latitude: Mapped[float] = mapped_column(Float, nullable=False)
    longitude: Mapped[float] = mapped_column(Float, nullable=False)

    organizations: Mapped[list["Organization"]] = relationship("Organization", back_populates="building")

    def __repr__(self):
        return f"<Building(id={self.id}, address='{self.address}')>"

class Organization(Base):
    __tablename__ = "organization"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    building_id: Mapped[int] = mapped_column(ForeignKey("building.id", ondelete="CASCADE"), nullable=False)

    building: Mapped["Building"] = relationship("Building", back_populates="organizations")
    phones: Mapped[list["Phone"]] = relationship("Phone", back_populates="organization", cascade="all, delete-orphan")
    activities: Mapped[list["Activity"]] = relationship(
        "Activity",
        secondary=organization_activity,
        back_populates="organizations"
    )

    def __repr__(self):
        return f"<Organization(id={self.id}, name='{self.name}')>"

class Phone(Base):
    __tablename__ = "phone"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    organization_id: Mapped[int] = mapped_column(ForeignKey("organization.id", ondelete="CASCADE"), nullable=False)
    number: Mapped[str] = mapped_column(String, nullable=False)

    organization: Mapped["Organization"] = relationship("Organization", back_populates="phones")

    def __repr__(self):
        return f"<Phone(id={self.id}, number='{self.number}')>"