from app.objects.types import Coordinates
from .base import BaseEntity


class BuildingEntity(BaseEntity):
    address: str
    coordinates: Coordinates