from __future__ import annotations
from typing import Optional, List, Generic, TypeVar
from datetime import date, datetime
from pydantic import BaseModel, ConfigDict

T = TypeVar("T")


class PageResponse(BaseModel, Generic[T]):
    content: List[T]
    total_elements: int
    total_pages: int


class PageRequest(BaseModel):
    page: int = 0
    size: int = 20


class UseCase1Base(BaseModel):
    dummy: Optional[str] = None


class UseCase1Create(UseCase1Base):
    pass


class UseCase1Update(UseCase1Base):
    pass


class UseCase1Read(UseCase1Base):
    model_config = ConfigDict(from_attributes=True)

    id1: Optional[datetime] = None
    id2: Optional[str] = None
