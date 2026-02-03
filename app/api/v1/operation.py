from dependency_injector.wiring import Provide, inject
from fastapi import APIRouter, Depends, Path, status
from typing import List

from app.core.abstracts import IOperationService
from app.core.openapi import ENDPOINTS_METADATA
from app.containers import Container
from app.objects.types import UInt
from app.objects import schemas


operation_router = APIRouter(prefix="/operations")


@operation_router.post(
    "",
    response_model=schemas.CreateOperationResponse, 
    status_code=status.HTTP_201_CREATED,
    **ENDPOINTS_METADATA["create_operation"],
)
@inject
async def create_operation(
    data: schemas.CreateOperationRequest,
    operation_service: IOperationService = Depends(Provide[Container.services.operation_service]),
):
    operation_id = await operation_service.create(data.name, data.parent_id)
    return {"operation_id": operation_id}


@operation_router.put(
    "/{operation_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    **ENDPOINTS_METADATA["update_operation"],
)
@inject
async def update_operation(
    data: schemas.UpdateOperationRequest,
    operation_id: UInt = Path(description="ID of the operation to update"),
    operation_service: IOperationService = Depends(Provide[Container.services.operation_service]),
):
    await operation_service.update(operation_id, data.name, data.parent_id)


@operation_router.delete(
    "/{operation_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    **ENDPOINTS_METADATA["delete_operation"],
)
@inject
async def delete_operation(
    operation_id: UInt = Path(description="ID of the operation to delete"),
    operation_service: IOperationService = Depends(Provide[Container.services.operation_service]),
):
    await operation_service.delete(operation_id)


@operation_router.get(
    "/{operation_id}",
    response_model=schemas.OperationResponse,
    **ENDPOINTS_METADATA["get_operation"],
)
@inject
async def get_operation(
    operation_id: UInt = Path(description="ID of the operation to recieve"),
    operation_service: IOperationService = Depends(Provide[Container.services.operation_service]),
):
    return await operation_service.get(operation_id)


@operation_router.get(
    "/{operation_id}/organizations",
    response_model=List[schemas.OrganizationResponse],
    **ENDPOINTS_METADATA["get_organizations_from_children"],
    )
@inject
async def get_organizations_from_children(
    operation_id: UInt = Path(description="The ID of the parent operation for obtaining subsidiaries"),
    operation_service: IOperationService = Depends(Provide[Container.services.operation_service]),
):
    return await operation_service.get_organizations_from_children(operation_id)