from sqlalchemy.orm import DeclarativeBase

from compatibilities.db.meta import meta


class Base(DeclarativeBase):
    """Base for all models."""

    metadata = meta
