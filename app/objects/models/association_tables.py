from __future__ import annotations

from sqlalchemy import Column, ForeignKey, Integer, Table

from .base import BaseModel


organizations_operations = Table(
    "organizations_operations",
    BaseModel.metadata,
    Column[int](
        "organization_id",
        Integer,
        ForeignKey("organizations.id", ondelete="CASCADE"),
        nullable=False,
    ),
    Column[int](
        "operation_id",
        Integer,
        ForeignKey("operations.id", ondelete="CASCADE"),
        nullable=False
    ),
)