from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import DateTime, ForeignKey, Index, func
from sqlalchemy.orm import Mapped, declared_attr, mapped_column
from sqlalchemy.dialects.postgresql import UUID as PG_UUID

# UUIDPrimaryKeyMixin
        # Har model ko UUID-based primary key deta hai (auto-incrementing integer IDs ke bajay, jo        distributed systems aur public APIs mein guess karna mushkil hota hai).
class UUIDPrimaryKeyMixin:
    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        default=uuid4
    )

# TimeStampMixin
        # Har row ke liye created_at aur updated_at UTC/timezone-aware columns add karta hai, taaki DB-level par record creation aur modification track ho sake.
class TimeStampMixin:

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at : Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

# TenentScopedMixin
        # Multi-tenant architecture ke liye har table ko tenant_id se bind karta hai aur us par index banata hai, taaki tenant-wise queries fast rahein aur data isolation asaan ho.
class TenentScopedMixin:
    @declared_attr
    def tenant_id(cls)-> Mapped[UUID]:
        return mapped_column(
            PG_UUID(as_uuid=True),
            ForeignKey('tenants.id',ondelete="CASCADE"),
            nullable=False
        )

    @declared_attr
    def __table_args__(cls):
        return (Index(f"ix_{cls.__tablename__}_tenant_id", "tenant_id"),)

