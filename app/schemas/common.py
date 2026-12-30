from datetime import datetime
from typing import Generic, TypeVar
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


itemT = TypeVar("itemT")

class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)

class ORMModelForbid(BaseModel):
    model_config = ConfigDict(extra='forbid')

# forbid  :	 Extra field aayi toh error (422) — strict API contract ke liye best.
# ignore  :	 Extra field ko chupchaap drop kar deta hai, error nahi aata.
# allow	  :  Extra field ko object ke andar rakh leta hai (kabhi-kabhi typo chhup jaata hai).


class TimestampedRead(ORMModel):
    id: UUID
    created_at: datetime
    updated_at: datetime

class Page(ORMModel,Generic[itemT]):
    items: list[itemT]
    total: int
    limit : int
    offset: int

class Description(ORMModelForbid):
      description:str| None = Field(
            default=None,
            max_length=2000
        )
      @field_validator('description',mode='before')
      @classmethod
      def normalize_description(cls, value:object)->object:
           if isinstance(value,str):
                stripped = value.strip()
                return stripped or None
           return value