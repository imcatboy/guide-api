from __future__ import annotations

from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING, List
from geoalchemy2 import Geography
from sqlalchemy import String

from .base import BaseModel

if TYPE_CHECKING:
    from .organization import OrganizationModel


class BuildingModel(BaseModel):
    __tablename__ = "buildings"
    fk_key = "building_id"

    address: Mapped[str] = mapped_column(String(255))
    coordinates: Mapped[Geography] = mapped_column(
        Geography("POINT", srid=4326)
    )
    organizations: Mapped[List[OrganizationModel]] = relationship(
        back_populates="building"
    )