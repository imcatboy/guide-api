from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from .abstracts import IUnitOfWork


class SQLAlchemyUnitOfWork(IUnitOfWork):

    def __init__(self, session_factory: async_sessionmaker[AsyncSession]):
        self._session_factory = session_factory
        self._session: AsyncSession | None = None

    async def __aenter__(self):
        from app.repositories import BuildingRepository, OperationRepository, OrganizationRepository

        self._session = self._session_factory()
        self.building_repository = BuildingRepository(self._session)
        self.operation_repository = OperationRepository(self._session)
        self.organization_repository = OrganizationRepository(self._session)
        return self

    async def __aexit__(self, *args):
        if self._session is not None:
            if args[0] is not None:
                await self._session.rollback()
            
            await self._session.close()
            self._session = None

    async def commit(self):
        await self._session.commit()

    async def rollback(self):
        await self._session.rollback()
