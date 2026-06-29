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

    id = Column("id", Integer, primary_key=True)
    login = Column("login", String, nullable=True)
    password = Column("password", String, nullable=True)
    email = Column("email", String, nullable=True)
    isEnabled = Column("is_enabled", Boolean, nullable=True)
    civility = Column("civility", String, nullable=True)
    countryCode = Column("country_code", String, nullable=True)
    firstName = Column("first_name", String, nullable=True)
    lastName = Column("last_name", String, nullable=True)
    creationDate = Column("creation_date", DateTime, nullable=True)
    creationAuthor = Column("creation_author", String, nullable=True)
    lastModificationDate = Column("last_modification_date", DateTime, nullable=True)
    lastModificationAuthor = Column("last_modification_author", String, nullable=True)
    version = Column("version", Integer, nullable=True)
    passport = relationship("Passport", foreign_keys="[Passport.holderId]", uselist=False, overlaps="holderId_rel")

    def __repr__(self) -> str:
        return f"<User id={self.id!r}>"
