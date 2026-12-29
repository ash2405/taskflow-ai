from enum import Enum, StrEnum
from uuid import UUID

from sqlalchemy import ForeignKey, Index, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import UUID as PG_UUID

from app.models.mixins import UUIDPrimaryKeyMixin, TimeStampMixin
from app.db.session import Base


class TaskStatus(StrEnum):
    TODO = "todo"
    IN_PROGESS = "in_progess"
    DONE = "done"
    BLOCKED = "blocked"

class TaskPriority(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    URGENT = "urgent"

class Task(UUIDPrimaryKeyMixin,TimeStampMixin,Base):
    __tablename__ = "task"

    __table_args__ = (
        Index("ix_tasks_tenant_project_status", "tenant_id", "project_id", "status"),
        Index("ix_tasks_tenant_assignee", "tenant_id", "assignee_id"),
    )

    tenant_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("tenants.id", ondelete="CASCADE"),
        nullable=False,
    )
    project_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("projects.id", ondelete="CASCADE"),
        nullable=False,
    )
    assignee_id: Mapped[UUID | None] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )

    title: Mapped[str] = mapped_column(String(200), nullable=False)
    
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    status: Mapped[TaskStatus] = mapped_column(
        Enum(TaskStatus,name="task_status_enum"),
        default=TaskStatus.TODO,
        nullable=False
    )

    priority: Mapped[TaskPriority] = mapped_column(
        Enum(TaskPriority, name="task_priority_enum"),
        default=TaskPriority.MEDIUM,
        nullable=False,
    )

    project = relationship("Project", back_populates="tasks")
