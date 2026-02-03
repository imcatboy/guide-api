from sqlalchemy import select
from typing import List

from .base import BaseRepository
from app.objects import entities, models, dtos


class OperationRepository(BaseRepository):

    async def create(self, dto: dtos.CreateOperationDTO) -> int:
        operation = models.OperationModel(name=dto.name, level=dto.level)
        await self.set_optional_relation(operation, models.OperationModel, dto.parent_id, "parent_operation_id")
        self.session.add(operation)
        await self.session.flush()
        return operation.id


    async def update(self, id: int, dto: dtos.UpdateOperationDTO) -> None:
        operation = await self.get_by_id(models.OperationModel, id)
        await self.set_optional_relation(operation, models.OperationModel, dto.parent_id, "parent_operation_id")

        if dto.name is not None:
            operation.name = dto.name
        if dto.level is not None:
            operation.level = dto.level
        
        await self.session.flush()


    async def delete(self, id: int) -> None:
        operation = await self.get_by_id(models.OperationModel, id)
        await self.session.delete(operation)


    async def get_organizations_from_children(self, id: int) -> List[entities.OrganizationEntity]:
        cte = (
            select(models.OperationModel.id)
            .where(models.OperationModel.id == id)
            .cte(name="descendants", recursive=True)
        )
        cte_recursive = select(models.OperationModel.id).join(
            cte, models.OperationModel.parent_operation_id == cte.c.id
        )
        cte = cte.union_all(cte_recursive)
        result = await self.session.execute(
            select(models.OrganizationModel)
            .join(models.OrganizationModel.operations)
            .where(models.OperationModel.id.in_(select(cte.c.id)))
            .distinct()
        )
        return [entities.OrganizationEntity.model_validate(organization) for organization in result.scalars().all()]


    async def get(self, id: int) -> entities.OperationEntity:
        operation = await self.get_by_id(models.OperationModel, id)
        return entities.OperationEntity.model_validate(operation)