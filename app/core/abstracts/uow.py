from abc import ABC, abstractmethod

from .repositories import *


class IUnitOfWork(ABC):
    building_repository: IBuildingRepository
    operation_repository: IOperationRepository
    organization_repository: IOrganizationRepository


    @abstractmethod
    async def commit(self) -> None: ...


    @abstractmethod
    async def rollback(self) -> None: ...