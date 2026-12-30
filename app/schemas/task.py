from uuid import UUID

from pydantic import Field, field_validator, model_validator

from app.schemas.common import Description, TimestampedRead
from app.models import TaskStatus , TaskPriority

class TaskCreate(Description):
    project_id: UUID
    assignee_id: UUID | None = None
    title: str = Field(min_length=2, max_length=200)
    status: TaskStatus = TaskStatus.TODO
    priority: TaskPriority = TaskPriority.MEDIUM
    @field_validator("title",mode="before")
    @classmethod
    def normalize_title(cls,value:object)->object:
        if isinstance(value,str):
            return value.strip()
        return value

class TaskUpdate(Description):
    assignee_id: UUID | None = None
    title: str | None = Field(default=None, min_length=2, max_length=200)
    status: TaskStatus | None = None
    priority: TaskPriority | None = None
    
    @field_validator("title", mode="before")
    @classmethod
    def normalize_title(cls, value: object) -> object:
        if isinstance(value, str):
            stripped = value.strip()
            if not stripped:
                raise ValueError("title cannot be blank.")
            return stripped
        return value
    
    @model_validator(mode="after")
    def ensure_at_least_one_field(self)->"TaskUpdate":
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided for update.")
        return self

class TaskRead(TimestampedRead):
    tenant_id: UUID
    project_id: UUID
    assignee_id: UUID | None
    title: str
    description: str | None
    status: TaskStatus
    priority: TaskPriority