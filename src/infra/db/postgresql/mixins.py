# mypy: disable-error-code="call-overload"
from datetime import datetime

from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlmodel import Field, SQLModel, text

from config.settings import settings


class Model(SQLModel):
    __table_args__ = {"schema": settings.DEFAULT_DB_SCHEMA}

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)

        name = cls.__name__
        cls.__tablename__ = name[0].lower() + "".join(
            "_" + c.lower() if c.isupper() else c for c in name[1:]
        )

    id: int | None = Field(default=None, primary_key=True)


class TimestampMixin(SQLModel):
    """Mixin class for timestamp fields with server defaults."""

    created_at: datetime = Field(
        nullable=False,
        sa_type=TIMESTAMP(timezone=True),
        sa_column_kwargs={"server_default": text("CURRENT_TIMESTAMP")},
    )

    modified_at: datetime = Field(
        nullable=False,
        sa_type=TIMESTAMP(timezone=True),
        sa_column_kwargs={
            "server_default": text("CURRENT_TIMESTAMP"),
            "onupdate": text("CURRENT_TIMESTAMP"),
        },
    )


class TimeframeMixin(SQLModel):
    """Mixin class for timeframe fields."""

    start_at: datetime | None = Field(
        default=None, nullable=True, sa_type=TIMESTAMP(timezone=True)
    )
    end_at: datetime | None = Field(
        default=None, nullable=True, sa_type=TIMESTAMP(timezone=True)
    )
