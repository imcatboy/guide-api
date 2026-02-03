from typing import List, Optional, Set

from .base import BaseRequest, BaseResponse, EntityResponse
from app.objects.types import UInt, PhoneNumber, String255


class CreateOrganizationRequest(BaseRequest):
    name: String255
    phone_numbers: Set[PhoneNumber]
    building_id: UInt
    operation_ids: Set[UInt]


class UpdateOrganizationRequest(BaseRequest):
    name: Optional[String255] = None
    phone_numbers: Optional[Set[PhoneNumber]] = None
    building_id: Optional[UInt] = None
    operation_ids: Optional[Set[UInt]] = None


class CreateOrganizationResponse(BaseResponse):
    organization_id: int


class OrganizationResponse(EntityResponse):
    name: str
    phone_numbers: List[str]
    building_id: int