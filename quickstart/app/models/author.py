from __future__ import annotations
from typing import Optional, List
from datetime import date, datetime
from sqlalchemy import (
    BigInteger, Boolean, Column, Date, DateTime, ForeignKey,
    Integer, LargeBinary, Numeric, String,
)
from sqlalchemy.orm import relationship

from ..database import Base


class Author(Base):
    __tablename__ = "author"

    id = Column(Integer, primary_key=True)
    civility = Column(String, nullable=True)
    lastName = Column(String, nullable=True)
    firstName = Column(String, nullable=True)
    email = Column(String, nullable=True)
    birthDate = Column(Date, nullable=True)
    birthDateTime = Column(DateTime, nullable=True)
    favoriteAuthorId = Column(Integer, ForeignKey("author.id"), nullable=True)
    favoriteAuthorId_rel = relationship("Author", foreign_keys=[favoriteAuthorId])

    def __repr__(self) -> str:
        return f"<Author id={self.id!r}>"
