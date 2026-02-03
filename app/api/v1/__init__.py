from fastapi import APIRouter

from .organization import organization_router
from .operation import operation_router
from .building import building_router


v1_rounter = APIRouter(prefix="/v1")
v1_rounter.include_router(organization_router)
v1_rounter.include_router(operation_router)
v1_rounter.include_router(building_router)