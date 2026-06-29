from __future__ import annotations
from typing import Optional, List
from datetime import date, datetime
from sqlalchemy import (
    BigInteger, Boolean, Column, Date, DateTime, ForeignKey,
    Integer, LargeBinary, Numeric, String,
)
from sqlalchemy.orm import relationship

from ..database import Base


class Role(Base):
    __tablename__ = "role"

    id = Column("id", Integer, primary_key=True)
    roleName = Column("role_name", String, nullable=True)

    def __repr__(self) -> str:
        return f"<Role id={self.id!r}>"
