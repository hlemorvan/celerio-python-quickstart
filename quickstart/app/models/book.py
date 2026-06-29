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

    id = Column("id", Integer, primary_key=True)
    title = Column("title", String, nullable=True)
    summary = Column("summary", String, nullable=True)
    extractBinary = Column("extract_binary", LargeBinary, nullable=True)
    extractFileName = Column("extract_file_name", String, nullable=True)
    extractContentType = Column("extract_content_type", String, nullable=True)
    extractSize = Column("extract_size", BigInteger, nullable=True)
    publicationDate = Column("publication_date", Date, nullable=True)
    bestSeller = Column("best_seller", Boolean, nullable=True)
    price = Column("price", Numeric(precision=18, scale=2), nullable=True)
    authorId = Column("author_id", Integer, ForeignKey("author.id"), nullable=True)
    authorId_rel = relationship("Author", foreign_keys=[authorId])
    coAuthorId = Column("co_author_id", Integer, ForeignKey("author.id"), nullable=True)
    coAuthorId_rel = relationship("Author", foreign_keys=[coAuthorId])

    def __repr__(self) -> str:
        return f"<Book id={self.id!r}>"
