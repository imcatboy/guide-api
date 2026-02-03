from dependency_injector import containers, providers

from app.services import *


class ServicesContainer(containers.DeclarativeContainer):
    
    operation_service: OperationService = providers.Factory(OperationService)

    building_service: BuildingService = providers.Factory(BuildingService)

    organization_service: OrganizationService = providers.Factory(OrganizationService)