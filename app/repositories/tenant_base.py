from collections.abc import Sequence
from typing import Any, Generic, TypeVar
from uuid import UUID

from sqlalchemy import Select, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import Base

TenantModelT = TypeVar("TenantModelT", bound=Base)

# TenantRepository — Composition + Tenant Guard
    # Kya karta hai: Apne andar model, session, aur tenant_id store karta hai, aur _base_stmt() mein WHERE tenant_id == self.tenant_id laga deta hai.
    # Notice karo (important detail): Hamare mein TenantRepository ne BaseRepository ko inherit nahi kiya, balki khud ka session + tenant_id wrapper rakha hai. Kyun?
        # Kyunki BaseRepository.get_by_id(id) tenant-unaware hai — agar TenantRepository usko inherit karke expose kar deta, to koi galti se bina tenant_id ke get_by_id() call kar sakta tha.
        # create() mein force karta hai ki obj.tenant_id == self.tenant_id rahe.
        # update_fields() mein id aur tenant_id ko overwrite hone se rokta hai.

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
