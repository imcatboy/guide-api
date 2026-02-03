from typing import List

from app.objects import entities, dtos, models
from .base import BaseService


class OrganizationService(BaseService):

    async def create(self, dto: dtos.CreateOrganizationDTO) -> int:
        return await self.uow.organization_repository.create(dto)


    async def update(self, id: int, dto: dtos.UpdateOrganizationDTO) -> None:
        return await self.uow.organization_repository.update(id, dto)


    async def delete(self, id: int) -> None:
        return await self.uow.organization_repository.delete(id)


    async def get_many(self, dto: dtos.GetOrganizationsDTO) -> List[entities.OrganizationEntity]:
        return await self.uow.organization_repository.get_many(dto)


    async def get(self, id: int) -> entities.OrganizationEntity:
        return await self.uow.organization_repository.get(id)