from __future__ import annotations
from typing import Optional, List
from datetime import date, datetime
from sqlalchemy import (
    BigInteger, Boolean, Column, Date, DateTime, ForeignKey,
    Integer, LargeBinary, Numeric, String,
)
from sqlalchemy.orm import relationship

from ..database import Base


class UseCase3(Base):
    __tablename__ = "useCase3"

    id1 = Column(DateTime, primary_key=True)
    id2 = Column(String, primary_key=True)
    dummy = Column(String, nullable=True)
    id2 = Column(Integer, ForeignKey("useCase2.id"), nullable=True)
    id2_rel = relationship("UseCase2", foreign_keys=[id2])

    def __repr__(self) -> str:
        return f"<UseCase3 id={self.id1!r}>"
