from typing import List, Optional

from app.objects import entities, exceptions, models, dtos
from app.core.config import settings
from .base import BaseService


class OperationService(BaseService):

    async def create(self, name: str, parent_id: Optional[int] = None) -> int:
        level: int = 0

        if parent_id is not None:
            parent = await self.get(parent_id)
            level = parent.level + 1

            if level > settings.MAX_OPERATION_LEVEL:
                raise exceptions.LevelExceededException(
                    level,
                    settings.MAX_OPERATION_LEVEL
                )
            
        dto = dtos.CreateOperationDTO(
            name=name,
            level=level,
            parent_id=parent_id
        )
        return await self.uow.operation_repository.create(dto)


    async def update(self, id: int, name: Optional[str] = None, parent_id: Optional[int] = None) -> None:
        level: Optional[int] = None
        
        if parent_id == 0:
            level = 0
        elif parent_id is not None:
            parent = await self.get(parent_id)
            level = parent.level + 1

            if level > settings.MAX_OPERATION_LEVEL:
                raise exceptions.LevelExceededException(
                    level,
                    settings.MAX_OPERATION_LEVEL
                )
        
        dto = dtos.UpdateOperationDTO(
            name=name,
            level=level,
            parent_id=parent_id
        )
        return await self.uow.operation_repository.update(id, dto)


    async def delete(self, id: int) -> None:
        return await self.uow.operation_repository.delete(id)


    async def get_organizations_from_children(self, id: int) -> List[entities.OrganizationEntity]:
        return await self.uow.operation_repository.get_organizations_from_children(id)


    async def get(self, id: int) -> entities.OperationEntity:
        return await self.uow.operation_repository.get(id)