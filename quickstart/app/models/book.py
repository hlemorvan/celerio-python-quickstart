from __future__ import annotations
from typing import Optional, List
from datetime import date, datetime
from sqlalchemy import (
    BigInteger, Boolean, Column, Date, DateTime, ForeignKey,
    Integer, LargeBinary, Numeric, String,
)
from sqlalchemy.orm import relationship

from ..database import Base


class Book(Base):
    __tablename__ = "book"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=True)
    summary = Column(String, nullable=True)
    extractBinary = Column(LargeBinary, nullable=True)
    extractFileName = Column(String, nullable=True)
    extractContentType = Column(String, nullable=True)
    extractSize = Column(BigInteger, nullable=True)
    publicationDate = Column(Date, nullable=True)
    bestSeller = Column(Boolean, nullable=True)
    price = Column(Numeric(precision=18, scale=2), nullable=True)
    authorId = Column(Integer, ForeignKey("author.id"), nullable=True)
    authorId_rel = relationship("Author", foreign_keys=[authorId])
    coAuthorId = Column(Integer, ForeignKey("author.id"), nullable=True)
    coAuthorId_rel = relationship("Author", foreign_keys=[coAuthorId])

    def __repr__(self) -> str:
        return f"<Book id={self.id!r}>"
