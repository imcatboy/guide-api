from typing import List, Optional, Tuple
from sqlalchemy import func, select

from app.objects import entities, models
from .base import BaseRepository


class BuildingRepository(BaseRepository):

    async def create(self, address: str, coordinates: Tuple[float, float]) -> int:
        building = models.BuildingModel(address=address, coordinates=func.ST_MakePoint(*coordinates))
        self.session.add(building)
        await self.session.flush()
        return building.id


    async def update(self, id: int, address: Optional[str], coordinates: Optional[Tuple[float, float]]) -> None:
        building = await self.get_by_id(models.BuildingModel, id)

        if address is not None:
            building.address = address
        if coordinates is not None:
            building.coordinates = func.ST_MakePoint(*coordinates)
        
        await self.session.flush()


    async def delete(self, id: int) -> None:
        building = await self.get_by_id(models.BuildingModel, id)
        await self.session.delete(building)


    async def get_near(self, coordinates: Tuple[float, float], radius: float) -> List[entities.BuildingEntity]:
        result = await self.session.execute(
            select(models.BuildingModel)
            .where(
                func.ST_DWithin(
                    models.BuildingModel.coordinates,
                    func.ST_MakePoint(*coordinates),
                    radius
                )
            )
        )
        return [entities.BuildingEntity.model_validate(building) for building in result.scalars().all()]


    async def get_near_organizations(self, coordinates: Tuple[float, float], radius: float) -> List[entities.OrganizationEntity]:
        result = await self.session.execute(
            select(models.OrganizationModel)
            .join(models.BuildingModel, models.OrganizationModel.building_id == models.BuildingModel.id)
            .where(
                func.ST_DWithin(
                    models.BuildingModel.coordinates,
                    func.ST_MakePoint(*coordinates),
                    radius
                )
            )
        )
        return [entities.OrganizationEntity.model_validate(organization) for organization in result.scalars().all()]


    async def get(self, id: int) -> entities.BuildingEntity:
        building = await self.get_by_id(models.BuildingModel, id)
        return entities.BuildingEntity.model_validate(building)