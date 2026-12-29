from uuid import UUID

from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from app.models.mixins import UUIDPrimaryKeyMixin , TimeStampMixin
from app.db.session import Base
from sqlalchemy import ForeignKey, Index, String, Text, UniqueConstraint
class Project(UUIDPrimaryKeyMixin,TimeStampMixin,Base):
    __tablename__ = "projects"

    __table_args__ = (
        UniqueConstraint("tenant_id","key" , name='uq_tenant_project_key'),

        # WHERE tenant_id = ... waale queries ko fast banata hai (jaise kisi tenant ke saare projects load karna).
        # tenant_id column par ek B-tree index banata hai.
        Index("ix_projects_tenant_id", "tenant_id")
        )

    tenant_id : Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("tenants.id", ondelete="CASCADE"),
        nullable=False,
    )

    key: Mapped[str] = mapped_column(String(24), nullable=False)

    name: Mapped[str] = mapped_column(String(150), nullable=False)

    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    tenant = relationship("Tenant", back_populates="projects")

    tasks = relationship("Task", back_populates="project", cascade="all, delete-orphan")