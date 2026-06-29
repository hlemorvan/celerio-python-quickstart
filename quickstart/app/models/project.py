from __future__ import annotations
from typing import Optional, List
from datetime import date, datetime
from sqlalchemy import (
    BigInteger, Boolean, Column, Date, DateTime, ForeignKey,
    Integer, LargeBinary, Numeric, String,
)
from sqlalchemy.orm import relationship

from ..database import Base


class Project(Base):
    __tablename__ = "project"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=True)
    url = Column(String, nullable=True)
    openSource = Column(Boolean, nullable=True)
    authorId = Column(Integer, ForeignKey("author.id"), nullable=True)
    authorId_rel = relationship("Author", foreign_keys=[authorId])

    def __repr__(self) -> str:
        return f"<Project id={self.id!r}>"
