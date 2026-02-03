from abc import ABC, abstractmethod
from typing import List

from app.objects import dtos, entities


class IOperationRepository(ABC):

    @abstractmethod
    async def create(self, dto: dtos.CreateOperationDTO) -> int: ...


    @abstractmethod
    async def update(self, id: int, dto: dtos.UpdateOperationDTO) -> None: ...


    @abstractmethod
    async def delete(self, id: int) -> None: ...


    @abstractmethod
    async def get_organizations_from_children(self, id: int) -> List[entities.OrganizationEntity]: ...


    @abstractmethod
    async def get(self, id: int) -> entities.OperationEntity: ...