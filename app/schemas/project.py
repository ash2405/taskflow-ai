
from uuid import UUID

from pydantic import Field, field_validator, model_validator

from app.schemas.common import Description, TimestampedRead

class ProjectCreate(Description):
    key:str = Field(
        min_length=2,
        max_length=24,
        pattern=r"^[A-Z][A-Z0-9_]*$"
    )

    name: str = Field(
        min_length=2,
        max_length=120
    )

    @field_validator('key',mode='before')
    @classmethod
    def normalize_key(cls , value:object)-> object:
         if isinstance(value,str):
              upper = value.strip().upper()
              return upper
         return value


class ProjectUpdate(Description):
    name:str | None = Field(
        default=None,
        min_length=2,
        max_length=120
    )
  
    @field_validator('name',mode='before')
    @classmethod
    def normalize_name(cls, value:object)->object:
         if isinstance(value,str):
              stripped = value.strip()
              return stripped or None
         return value

    @model_validator(mode="after")
    def ensure_at_least_one_field(self)->"ProjectUpdate":
         if not self.model_fields_set:
              raise ValueError("At least one field must be provided for update.")
         return self

class ProjectRead(TimestampedRead):
     name:str
     key:str
     description: str | None = None
     tenant_id: UUID