from pydantic import Field

from app.schemas.common import ORMModelForbid, TimestampedRead


class TenantCreate(ORMModelForbid):
    name:str = Field(
        min_length=2,
        max_length=180
    )

    slug:str = Field(
        min_length=2,
        max_length=180,
        pattern=r"^[a-z0-9]+(?:-[a-z0-9]+)*$"
    )

class TenantUpdate(ORMModelForbid):
    name:str = Field(
        default=None,
        min_length=2,
        max_length=180
    )

    is_active: bool | None = None

class TenantRead(TimestampedRead):
    name:str
    slug: str
    is_active: bool