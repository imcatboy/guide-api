from typing import List

from .base import BaseEntity


class OrganizationEntity(BaseEntity):
    name: str
    phone_numbers: List[str]
    building_id: int