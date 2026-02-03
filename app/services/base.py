from app.core import UOWContextManager


class BaseService:

    @property
    def uow(self):
        return UOWContextManager.get_current_uow()