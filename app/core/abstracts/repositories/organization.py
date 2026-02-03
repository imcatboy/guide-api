from abc import ABC, abstractmethod
from typing import List

from app.objects import dtos, entities


class IOrganizationRepository(ABC):

    @abstractmethod
    async def create(self, dto: dtos.CreateOrganizationDTO) -> int: ...


    @abstractmethod
    async def update(self, id: int, dto: dtos.UpdateOrganizationDTO) -> None: ...


    @abstractmethod
    async def delete(self, id: int) -> None: ...


    @abstractmethod
    async def get_many(self, dto: dtos.GetOrganizationsDTO) -> List[entities.OrganizationEntity]: ...


    @abstractmethod
    async def get(self, id: int) -> entities.OrganizationEntity: ...