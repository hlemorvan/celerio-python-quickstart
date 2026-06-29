from __future__ import annotations
from typing import Optional, List
from datetime import date, datetime
from sqlalchemy import (
    BigInteger, Boolean, Column, Date, DateTime, ForeignKey,
    Integer, LargeBinary, Numeric, String,
)
from sqlalchemy.orm import relationship

from ..database import Base


class Passport(Base):
    __tablename__ = "passport"

    id = Column("id", Integer, primary_key=True)
    passportNumber = Column("passport_number", String, nullable=True)
    expirationDate = Column("expiration_date", Date, nullable=True)
    holderId = Column("holder_id", Integer, ForeignKey("user.id"), nullable=True)
    holderId_rel = relationship("User", foreign_keys=[holderId])

    def __repr__(self) -> str:
        return f"<Passport id={self.id!r}>"
