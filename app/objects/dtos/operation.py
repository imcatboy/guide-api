from typing import Optional
from .base import BaseDTO


class CreateOperationDTO(BaseDTO):
    name: str
    level: int
    parent_id: Optional[int] = None


class UpdateOperationDTO(BaseDTO):
    name: Optional[str] = None
    level: Optional[int] = None
    parent_id: Optional[int] = None