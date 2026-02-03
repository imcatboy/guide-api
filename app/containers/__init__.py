from dependency_injector import containers, providers

from app.core import SQLAlchemyUnitOfWork

from .database import DatabaseContainer
from .services import ServicesContainer


class Container(containers.DeclarativeContainer):
    wiring_config = containers.WiringConfiguration(
        packages=["app.api"]
    )

    database = providers.Container(DatabaseContainer)

    uow = providers.Factory(
        SQLAlchemyUnitOfWork, session_factory=database.session_factory
    )

    services = providers.Container(ServicesContainer)