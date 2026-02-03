from typing import Optional

from .base import BaseRequest, BaseResponse, EntityResponse
from app.objects.types import UInt, String255


class CreateOperationRequest(BaseRequest):
    name: String255
    parent_id: Optional[UInt] = None


class UpdateOperationRequest(BaseRequest):
    name: Optional[String255]
    parent_id: Optional[UInt] = None


class CreateOperationResponse(BaseResponse):
    operation_id: int


class OperationResponse(EntityResponse):
    name: str
    level: int
    parent_operation_id: Optional[int]