# from typing import TYPE_CHECKING

from enum import StrEnum

import sqlmodel as sm
from sqlalchemy.dialects.postgresql import ENUM

from config.settings import settings
from src.infra.db.postgresql import Model
from src.infra.db.postgresql.mixins import TimestampMixin

from .organization import BusinessUnit, IndependentCompany

# if TYPE_CHECKING:
#     from .project import Project


class UserRole(StrEnum):
    ADMIN = "admin"
    USER = "user"


class User(TimestampMixin, Model, table=True):
    email: str = sm.Field(unique=True)
    role: UserRole = sm.Field(
        default=UserRole.USER,
        sa_column=sm.Column(
            ENUM(UserRole, name="enum_app_user_role", schema=settings.DEFAULT_DB_SCHEMA),
            nullable=False,
            server_default=sm.text("'USER'"),
        ),
    )

    ic_id: int = sm.Field(
        foreign_key=f"{settings.DEFAULT_DB_SCHEMA}.{IndependentCompany.__tablename__}.id",  # pylint: disable=line-too-long
        default=None,
    )
    bu_id: int = sm.Field(
        foreign_key=f"{settings.DEFAULT_DB_SCHEMA}.{BusinessUnit.__tablename__}.id",
        default=None,
    )

    # projects: list["Project"] = sm.Relationship(back_populates="user")


class UserDetails(Model):
    email: str
