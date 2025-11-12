# from typing import TYPE_CHECKING
import uuid
from enum import Enum
from typing import Any

import sqlmodel as sm
from sqlalchemy.dialects.postgresql import ENUM, JSONB, UUID

from config.settings import settings
from src.infra.db.postgresql import Model
from src.infra.db.postgresql.mixins import TimeframeMixin, TimestampMixin

# if TYPE_CHECKING:
#     from .project import Project


class TaskStatus(Enum):
    QUEUED = 0
    STARTED = 1
    SUCCESS = 2
    FAILURE = 3
    RETRY = 4
    CANCELED = 5


class BackgroundTask(TimeframeMixin, TimestampMixin, Model, table=True):
    name: str
    task_id: uuid.UUID = sm.Field(sa_column=sm.Column(UUID))
    status: TaskStatus = sm.Field(
        default=TaskStatus.QUEUED,
        sa_column=sm.Column(
            ENUM(TaskStatus, name="enum_bg_status", schema=settings.DEFAULT_DB_SCHEMA)
        ),
    )
    task_meta: dict[str, Any] = sm.Field(
        default_factory=dict, sa_column=sm.Column(JSONB)
    )
    artifact: dict[str, Any] = sm.Field(default_factory=dict, sa_column=sm.Column(JSONB))
    traceback: str | None = None

    parent_id: str | None = None
    root_id: str | None = None
    chain_position: int | None = None
