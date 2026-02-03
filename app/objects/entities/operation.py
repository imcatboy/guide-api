from typing import Optional

from .base import BaseEntity


class OperationEntity(BaseEntity):
    name: str
    level: int
    parent_operation_id: Optional[int]