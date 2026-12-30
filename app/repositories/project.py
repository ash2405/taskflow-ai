from uuid import UUID

from app.repositories.tenant_base import TenantRepository
from app.models import Project
from sqlalchemy.ext.asyncio import AsyncSession

# ProjectRepository & TaskRepository — Domain Specialization
# Ye TenantRepository ko inherit karte hain (super().__init__(Task, session, tenant_id)).
# Isse inhe get_by_id(), list(), create(), update_fields(), delete() free mein mil jaate hain — aur sab ke sab automatically tenant_id scoped rehte hain.
# Upar se apni domain-specific queries add karte hain:
# ProjectRepository.get_by_key(key)
# TaskRepository.list_by_project(project_id, status=...)

class ProjectRepository(TenantRepository[Project]):
    def __init__(self,session:AsyncSession , tenant_id:UUID):
        super().__init__(session,Project,tenant_id)

    async def get_by_key(self,key:str)-> Project | None:
        stmt = self._base_stmt().where(Project.key == key)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none()