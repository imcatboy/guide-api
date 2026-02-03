from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.ext.asyncio import AsyncAttrs
from datetime import datetime


class BaseModel(DeclarativeBase, AsyncAttrs):
    fk_key: str

    id: Mapped[int] = mapped_column(primary_key=True)
    created_at: Mapped[datetime] = mapped_column(insert_default=datetime.now)
    updated_at: Mapped[datetime] = mapped_column(insert_default=datetime.now, onupdate=datetime.now)