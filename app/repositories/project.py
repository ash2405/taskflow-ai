from uuid import UUID

from app.repositories.tenant_base import TenantRepository
from app.models import Project
from sqlalchemy.ext.asyncio import AsyncSession
class ProjectRepository(TenantRepository[Project]):
    def __init__(self,session:AsyncSession , tenant_id:UUID):
        super().__init__(session,Project,tenant_id)

    async def get_by_key(self,key:str)-> Project | None:
        stmt = self._base_stmt().where(Project.key == key)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()