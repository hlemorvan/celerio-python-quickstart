from __future__ import annotations
from typing import Optional, List
from datetime import date, datetime
from sqlalchemy import (
    BigInteger, Boolean, Column, Date, DateTime, ForeignKey,
    Integer, LargeBinary, Numeric, String,
)
from sqlalchemy.orm import relationship

from ..database import Base


class UseCase2(Base):
    __tablename__ = "useCase2"

    id = Column(String, primary_key=True)
    dummy = Column(String, nullable=True)

    def __repr__(self) -> str:
        return f"<UseCase2 id={self.id!r}>"
