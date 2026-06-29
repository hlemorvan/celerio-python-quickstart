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

    id = Column("id", Integer, primary_key=True)
    civility = Column("civility", String, nullable=True)
    lastName = Column("last_name", String, nullable=True)
    firstName = Column("first_name", String, nullable=True)
    email = Column("email", String, nullable=True)
    birthDate = Column("birth_date", Date, nullable=True)
    birthDateTime = Column("birth_date_time", DateTime, nullable=True)
    favoriteAuthorId = Column("favorite_author_id", Integer, ForeignKey("author.id"), nullable=True)
    favoriteAuthorId_rel = relationship("Author", foreign_keys=[favoriteAuthorId])

    def __repr__(self) -> str:
        return f"<Author id={self.id!r}>"
