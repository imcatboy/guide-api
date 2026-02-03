from typing import Optional, Tuple

from app.objects.types import String255
from .base import BaseRequest, BaseResponse, EntityResponse


class CreateBuildingRequest(BaseRequest):
    address: String255
    coordinates: Tuple[float, float]


class UpdateBuildingRequest(BaseRequest):
    address: Optional[String255] = None
    coordinates: Optional[Tuple[float, float]] = None


class CreateBuildingResponse(BaseResponse):
    building_id: int


class BuildingResponse(EntityResponse):
    address: str
    coordinates: Tuple[float, float]