from typing import List, Optional, Tuple
from abc import ABC, abstractmethod

from app.objects import entities


class IBuildingRepository(ABC):

    @abstractmethod
    async def create(self, address: str, coordinates: Tuple[float, float]) -> int: ...


    @abstractmethod
    async def update(self, id: int, address: Optional[str], coordinates: Optional[Tuple[float, float]]) -> None: ...


    @abstractmethod
    async def delete(self, id: int) -> None: ...


    @abstractmethod
    async def get_near(self, coordinates: Tuple[float, float], radius: float) -> List[entities.BuildingEntity]: ...


    @abstractmethod
    async def get_near_organizations(self, coordinates: Tuple[float, float], radius: float) -> List[entities.OrganizationEntity]: ...


    @abstractmethod
    async def get(self, id: int) -> entities.OperationEntity: ...