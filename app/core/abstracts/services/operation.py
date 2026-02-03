from abc import ABC, abstractmethod
from typing import List, Optional

from app.objects import entities


class IOperationService(ABC):

    @abstractmethod
    async def create(self, name: str, parent_id: Optional[int]) -> int: ...


    @abstractmethod
    async def update(self, id: int, name: Optional[str], parent_id: Optional[int]) -> None: ...


    @abstractmethod
    async def delete(self, id: int) -> None: ...


    @abstractmethod
    async def get_organizations_from_children(self, id: int) -> List[entities.OrganizationEntity]: ...


    @abstractmethod
    async def get(self, id: int) -> entities.OperationEntity: ...