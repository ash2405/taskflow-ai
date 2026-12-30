from collections.abc import Sequence
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.task import Task, TaskStatus
from app.repositories.tenant_base import TenantRepository


class TaskRepository(TenantRepository[Task]):
    def __init__(self, session: AsyncSession, tenant_id: UUID) -> None:
        super().__init__(Task, session, tenant_id)

    async def list_by_project(
        self,
        project_id: UUID,
        *,
        status: TaskStatus | None = None,
        limit: int = 50,
        offset: int = 0,
    ) -> Sequence[Task]:
        stmt = self._base_stmt().where(Task.project_id == project_id)
        if status is not None:
            stmt = stmt.where(Task.status == status)
        stmt = stmt.order_by(Task.created_at.desc()).limit(limit).offset(offset)
        result = await self.session.execute(stmt)
        return result.scalars().all()
