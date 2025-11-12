# from typing import TYPE_CHECKING

# import sqlmodel as sm

# from config.settings import settings
# from src.infra.db.postgresql import Model
# from src.infra.db.postgresql.mixins import TimestampMixin

# if TYPE_CHECKING:
#     from .user import User


# class Project(TimestampMixin, Model, table=True):
#     name: str

#     user_id: int | None = sm.Field(
#         foreign_key=f"{settings.DEFAULT_DB_SCHEMA}.user.id", default=None
#     )

#     user: "User | None" = sm.Relationship(back_populates="projects")
