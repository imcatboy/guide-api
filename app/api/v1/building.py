from fastapi import APIRouter, Depends, Path, Query, status
from dependency_injector.wiring import Provide, inject
from typing import List, Tuple

from app.core.openapi import ENDPOINTS_METADATA
from app.core.abstracts import IBuildingService
from app.objects.types import UInt, ULong
from app.containers import Container
from app.objects import schemas


building_router = APIRouter(prefix="/buildings")


@building_router.get(
    "/near",
    response_model=List[schemas.BuildingResponse],
    **ENDPOINTS_METADATA["get_near_buildings"]
)
@inject
async def get_near_buildings(
    coordinates: Tuple[float, float] = Query(description="Coordinates of the circle point"),
    radius: ULong = Query(description="The radius of the circle in meters"),
    building_service: IBuildingService = Depends(Provide[Container.services.building_service]),
):
    return await building_service.get_near(coordinates, radius)


@building_router.get(
    "/near/organizations",
    response_model=List[schemas.OrganizationResponse],
    **ENDPOINTS_METADATA["get_near_organizations"]
)
@inject
async def get_near_organizations(
    coordinates: Tuple[float, float] = Query(description="Coordinates of the circle point"),
    radius: ULong = Query(description="The radius of the circle in meters"),
    building_service: IBuildingService = Depends(Provide[Container.services.building_service]),
):
    return await building_service.get_near_organizations(coordinates, radius)


@building_router.post(
    "",
    response_model=schemas.CreateBuildingResponse, 
    status_code=status.HTTP_201_CREATED,
    **ENDPOINTS_METADATA["create_building"]
)
@inject
async def create_building(
    data: schemas.CreateBuildingRequest,
    building_service: IBuildingService = Depends(Provide[Container.services.building_service]),
):
    building_id = await building_service.create(data.address, data.coordinates)
    return {"building_id": building_id}


@building_router.put(
    "/{building_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    **ENDPOINTS_METADATA["update_building"]
)
@inject
async def update_building(
    data: schemas.UpdateBuildingRequest,
    building_id: UInt = Path(description="ID of the building to update"),
    building_service: IBuildingService = Depends(Provide[Container.services.building_service]),
):
    await building_service.update(building_id, data.address, data.coordinates)


@building_router.delete(
    "/{building_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    **ENDPOINTS_METADATA["delete_building"]
)
@inject
async def delete_building(
    building_id: UInt = Path(description="ID of the building to delete"),
    building_service: IBuildingService = Depends(Provide[Container.services.building_service]),
):
    await building_service.delete(building_id)


@building_router.get(
    "/{building_id}",
    response_model=schemas.BuildingResponse,
    **ENDPOINTS_METADATA["get_building"]
)
@inject
async def get_building(
    building_id: UInt = Path(description="ID of the building to receive"),
    building_service: IBuildingService = Depends(Provide[Container.services.building_service]),
):
    return await building_service.get(building_id)