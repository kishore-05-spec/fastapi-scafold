import sqlmodel as sm

from config.settings import settings
from src.infra.db.postgresql import Model


class IndependentCompany(Model, table=True):
    name: str
    fullname: str = sm.Field(unique=True)


class BusinessUnit(Model, table=True):
    name: str

    ic_id: int = sm.Field(
        foreign_key=f"{settings.DEFAULT_DB_SCHEMA}.{IndependentCompany.__tablename__}.id",  # pylint: disable=line-too-long
        default=None,
    )
