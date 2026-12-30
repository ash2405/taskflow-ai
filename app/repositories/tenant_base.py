from collections.abc import Sequence
from typing import Any, Generic, TypeVar
from uuid import UUID

from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import Base

TenantModelT = TypeVar("TenantModelT", bound=Base)


class TenantRepository(Generic[TenantModelT]):
    def __init__(
        self,
        model: type[TenantModelT],
        session: AsyncSession,
        tenant_id: UUID,
    ) -> None:
        self.model = model
        self.session = session
        self.tenant_id = tenant_id

    def _base_stmt(self) -> Select[tuple[TenantModelT]]:
        return select(self.model).where(self.model.tenant_id == self.tenant_id)

    async def create(self, obj: TenantModelT) -> TenantModelT:
        if getattr(obj, "tenant_id", None) != self.tenant_id:
            setattr(obj, "tenant_id", self.tenant_id)
        self.session.add(obj)
        await self.session.flush()
        return obj

    async def get_by_id(self, entity_id: UUID) -> TenantModelT | None:
        stmt = self._base_stmt().where(self.model.id == entity_id)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()

    async def list(self, *, limit: int = 50, offset: int = 0) -> Sequence[TenantModelT]:
        stmt = self._base_stmt().limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return result.scalars().all()

    async def update_fields(self, obj: TenantModelT, values: dict[str, Any]) -> TenantModelT:
        for key, value in values.items():
            if key in {"id", "tenant_id"}:
                continue
            setattr(obj, key, value)
        await self.session.flush()
        return obj

    async def delete(self, obj: TenantModelT) -> None:
        await self.session.delete(obj)
        await self.session.flush()
