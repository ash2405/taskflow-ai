from typing import Any, Generic, TypeVar
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import Base

ModelT = TypeVar("ModelT", bound=Base)

# BaseRepository — Sabse Neeche Ka Generic Base
    # Kya karta hai: create(), get_by_id(), delete() jaise common kaam.
    # Generic ([ModelT]) kyun: Taaki ek hi class User, Tenant, ya kisi bhi model ke saath type-safe kaam kar sake.
    # Limitation: Isme tenant check nahi hai — isliye isko User ya Tenant jaise global tables ke liye use karte hain, Task ke liye directly nahi.

class BaseRepository(Generic[ModelT]):
    def __init__(self, model: type[ModelT], session: AsyncSession) -> None:
        self.model = model
        self.session = session

    async def create(self, obj: ModelT) -> ModelT:
        self.session.add(obj)
        await self.session.flush()
        return obj

    async def get_by_id(self, entity_id: UUID) -> ModelT | None:
        stmt = select(self.model).where(self.model.id == entity_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def delete(self, obj: ModelT) -> None:
        await self.session.delete(obj)
        await self.session.flush()
