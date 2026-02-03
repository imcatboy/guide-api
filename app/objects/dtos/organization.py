from typing import List, Optional
from .base import BaseDTO, GetDTO


class CreateOrganizationDTO(BaseDTO):
    name: str
    phone_numbers: List[str]
    building_id: int
    operation_ids: List[int]


class UpdateOrganizationDTO(BaseDTO):
    name: Optional[str] = None
    phone_numbers: Optional[List[str]] = None
    building_id: Optional[int] = None
    operation_ids: Optional[List[int]] = None


class GetOrganizationsDTO(GetDTO):
    building_id: Optional[int] = None
    operation_id: Optional[int] = None
    name: Optional[str] = None