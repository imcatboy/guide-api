from typing import List

from sqlalchemy import select

from app.objects import entities, dtos, models
from .base import BaseRepository


class OrganizationRepository(BaseRepository):

    async def create(self, dto: dtos.CreateOrganizationDTO) -> int:
        organization = models.OrganizationModel(name=dto.name, phone_numbers=dto.phone_numbers)
        await self.create_relation(organization, models.BuildingModel, dto.building_id)
        self.session.add(organization)
        await self.session.flush()
        await self.create_many_to_many_relation(
            organization,
            models.organizations_operations,
            models.OperationModel,
            dto.operation_ids,
        )
        return organization.id


    async def update(self, id: int, dto: dtos.UpdateOrganizationDTO) -> None:
        organization = await self.get_by_id(models.OrganizationModel, id)
        await self.update_relation(organization, models.BuildingModel, dto.building_id)
        await self.update_many_to_many_relation(
            organization,
            models.organizations_operations,
            models.OperationModel,
            dto.operation_ids,
        )
        
        if dto.name is not None:
            organization.name = dto.name
        if dto.phone_numbers is not None:
            organization.phone_numbers = dto.phone_numbers
        
        await self.session.flush()


    async def delete(self, id: int) -> None:
        organization = await self.get_by_id(models.OrganizationModel, id)
        await self.session.delete(organization)


    async def get_many(self, dto: dtos.GetOrganizationsDTO) -> List[entities.OrganizationEntity]:
        query = select(models.OrganizationModel).limit(dto.limit).offset(dto.offset)
        
        if dto.name is not None:
            query = query.where(models.OrganizationModel.name.ilike(f"%{dto.name}%"))
        if dto.building_id is not None:
            query = query.where(models.OrganizationModel.building_id == dto.building_id)
        if dto.operation_id is not None:
            query = query.where(models.OrganizationModel.operations.any(models.OperationModel.id == dto.operation_id))

        result = await self.session.execute(query)
        return [entities.OrganizationEntity.model_validate(organization) for organization in result.scalars().all()]


    async def get(self, id: int) -> entities.OrganizationEntity:
        organization = await self.get_by_id(models.OrganizationModel, id)
        return entities.OrganizationEntity.model_validate(organization)