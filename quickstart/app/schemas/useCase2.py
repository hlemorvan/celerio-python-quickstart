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


class UseCase2Base(BaseModel):
    dummy: Optional[str] = None


class UseCase2Create(UseCase2Base):
    pass


class UseCase2Update(UseCase2Base):
    pass


class UseCase2Read(UseCase2Base):
    model_config = ConfigDict(from_attributes=True)

    id: Optional[str] = None
