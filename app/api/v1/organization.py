from fastapi import APIRouter, Depends, Path, Query, status
from dependency_injector.wiring import Provide, inject
from typing import List, Optional

from app.objects.types import Limit, String255, UInt
from app.core.abstracts import IOrganizationService
from app.core.openapi import ENDPOINTS_METADATA
from app.objects import schemas, dtos
from app.containers import Container


organization_router = APIRouter(prefix="/organizations")


@organization_router.post(
    "",
    response_model=schemas.CreateOrganizationResponse, 
    status_code=status.HTTP_201_CREATED,
    **ENDPOINTS_METADATA["create_organization"]
)
@inject
async def create_organization(
    data: schemas.CreateOrganizationRequest,
    organization_service: IOrganizationService = Depends(Provide[Container.services.organization_service]),
):
    dto = dtos.CreateOrganizationDTO(**data.model_dump())
    organization_id = await organization_service.create(dto)
    return {"organization_id": organization_id}


@organization_router.put(
    "/{organization_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    **ENDPOINTS_METADATA["update_organization"]
)
@inject
async def update_organization(
    data: schemas.UpdateOrganizationRequest,
    organization_id: UInt = Path(description="ID of the building to update"),
    organization_service: IOrganizationService = Depends(Provide[Container.services.organization_service]),
):
    dto = dtos.UpdateOrganizationDTO(**data.model_dump())
    await organization_service.update(organization_id, dto)


@organization_router.delete(
    "/{organization_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    **ENDPOINTS_METADATA["delete_organization"]
)
@inject
async def delete_organization(
    organization_id: UInt = Path(description="ID of the building to delete"),
    organization_service: IOrganizationService = Depends(Provide[Container.services.organization_service]),
):
    await organization_service.delete(organization_id)


@organization_router.get(
    "/{organization_id}",
    response_model=schemas.OrganizationResponse,
    **ENDPOINTS_METADATA["get_organization"]
)
@inject
async def get_organization(
    organization_id: UInt = Path(description="ID of the building to receive"),
    organization_service: IOrganizationService = Depends(Provide[Container.services.organization_service]),
):
    return await organization_service.get(organization_id)


@organization_router.get(
    "",
    response_model=List[schemas.OrganizationResponse],
    **ENDPOINTS_METADATA["get_organizations"]
)
@inject
async def get_organizations(
    offset: Optional[UInt] = Query(
        None,
        description="Number of records to skip for pagination. Must be a non-negative integer."
    ),
    limit: Optional[Limit] = Query(
        None,
        description="Maximum number of records to return. Must be between 0 and 100 (inclusive)."
    ),
    building_id: Optional[UInt] = Query(
        None,
        description="Filter organizations by the ID of the building they are associated with."
    ),
    operation_id: Optional[UInt] = Query(
        None,
        description="Filter organizations by the ID of the operation they support or belong to."
    ),
    name: Optional[String255] = Query(
        None,
        description="Filter organizations by partial or full name match (case-insensitive)."
    ),
    organization_service: IOrganizationService = Depends(Provide[Container.services.organization_service]),
):
    dto = dtos.GetOrganizationsDTO(
        offset=offset,
        limit=limit,
        building_id=building_id,
        operation_id=operation_id,
        name=name,
    )
    return await organization_service.get_many(dto)