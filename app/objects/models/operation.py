from __future__ import annotations

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import CheckConstraint, ForeignKey, String
from typing import TYPE_CHECKING, List, Optional

from .association_tables import organizations_operations
from .base import BaseModel

if TYPE_CHECKING:
    from .organization import OrganizationModel


class OperationModel(BaseModel):
    __tablename__ = "operations"
    __table_args__ = (
        CheckConstraint('level >= 0', name='check_level_range'),
    )
    fk_key = "operation_id"

    name: Mapped[str] = mapped_column(String(255))
    level: Mapped[int] = mapped_column(insert_default=0)
    parent_operation_id: Mapped[Optional[int]] = mapped_column(ForeignKey("operations.id"))
    parent_operation: Mapped[Optional[OperationModel]] = relationship(
        back_populates="child_operations",
    )
    child_operations: Mapped[List[OperationModel]] = relationship(
        back_populates="parent_operation",
        remote_side=lambda: OperationModel.id,
    )
    organizations: Mapped[List[OrganizationModel]] = relationship(
        back_populates="operations",
        secondary=organizations_operations,
    )