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


class BookBase(BaseModel):
    title: Optional[str] = None
    summary: Optional[str] = None
    extractBinary: Optional[bytes] = None
    extractFileName: Optional[str] = None
    extractContentType: Optional[str] = None
    extractSize: Optional[int] = None
    publicationDate: Optional[date] = None
    bestSeller: Optional[bool] = None
    price: Optional[float] = None
    authorId: Optional[int] = None
    coAuthorId: Optional[int] = None


class BookCreate(BookBase):
    pass


class BookUpdate(BookBase):
    pass


class BookRead(BookBase):
    model_config = ConfigDict(from_attributes=True)

    id: Optional[int] = None
