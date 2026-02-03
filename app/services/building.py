from typing import List, Optional, Tuple

from app.objects import entities
from .base import BaseService


class BuildingService(BaseService):

    async def create(self, address: str, coordinates: Tuple[float, float]) -> int:
        return await self.uow.building_repository.create(address, coordinates)


    async def update(self, id: int, address: Optional[str], coordinates: Optional[Tuple[float, float]]) -> None:
        return await self.uow.building_repository.update(id, address, coordinates)


    async def delete(self, id: int) -> None:
        return await self.uow.building_repository.delete(id)


    async def get_near(self, coordinates: Tuple[float, float], radius: float) -> List[entities.BuildingEntity]:
        return await self.uow.building_repository.get_near(coordinates, radius)


    async def get_near_organizations(self, coordinates: Tuple[float, float], radius: float) -> List[entities.OrganizationEntity]:
        return await self.uow.building_repository.get_near_organizations(coordinates, radius)


    async def get(self, id: int) -> entities.BuildingEntity:
        return await self.uow.building_repository.get(id)