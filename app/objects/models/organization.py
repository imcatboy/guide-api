from __future__ import annotations

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ARRAY, ForeignKey, String
from typing import TYPE_CHECKING, List

from .association_tables import organizations_operations
from .base import BaseModel

if TYPE_CHECKING:
    from .operation import OperationModel
    from .building import BuildingModel


class OrganizationModel(BaseModel):
    __tablename__ = "organizations"
    fk_key = "organization_id"

    name: Mapped[str] = mapped_column(String(255))
    phone_numbers: Mapped[List[str]] = mapped_column(ARRAY(String(20)))
    building_id: Mapped[int] = mapped_column(ForeignKey("buildings.id"))
    building: Mapped[BuildingModel] = relationship(back_populates="organizations")
    operations: Mapped[List[OperationModel]] = relationship(
        back_populates="organizations",
        secondary=organizations_operations,
    )