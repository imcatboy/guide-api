from typing import Callable

from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request

from app.containers import Container
from app.core import UOWContext


class UOWHTTPContextMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next: Callable):
        uow = Container.uow()

        async with UOWContext(uow):
            try:
                response = await call_next(request)

                if response.status_code >= 400:
                    await uow.rollback()
                elif request.method in ("POST", "PUT", "PATCH", "DELETE"):
                    await uow.commit()

                return response

            except Exception as e:
                await uow.rollback()
                raise e
