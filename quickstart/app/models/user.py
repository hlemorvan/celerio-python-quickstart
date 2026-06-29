from __future__ import annotations
from typing import Optional, List
from datetime import date, datetime
from sqlalchemy import (
    BigInteger, Boolean, Column, Date, DateTime, ForeignKey,
    Integer, LargeBinary, Numeric, String,
)
from sqlalchemy.orm import relationship

from ..database import Base


class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True)
    login = Column(String, nullable=True)
    password = Column(String, nullable=True)
    email = Column(String, nullable=True)
    isEnabled = Column(Boolean, nullable=True)
    civility = Column(String, nullable=True)
    countryCode = Column(String, nullable=True)
    firstName = Column(String, nullable=True)
    lastName = Column(String, nullable=True)
    creationDate = Column(DateTime, nullable=True)
    creationAuthor = Column(String, nullable=True)
    lastModificationDate = Column(DateTime, nullable=True)
    lastModificationAuthor = Column(String, nullable=True)
    version = Column(Integer, nullable=True)
    passport = relationship("Passport", foreign_keys="[Passport.holderId]", uselist=False, overlaps="holderId_rel")

    def __repr__(self) -> str:
        return f"<User id={self.id!r}>"
