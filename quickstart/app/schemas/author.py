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


class AuthorBase(BaseModel):
    civility: Optional[str] = None
    lastName: Optional[str] = None
    firstName: Optional[str] = None
    email: Optional[str] = None
    birthDate: Optional[date] = None
    birthDateTime: Optional[datetime] = None
    favoriteAuthorId: Optional[int] = None


class AuthorCreate(AuthorBase):
    pass


class AuthorUpdate(AuthorBase):
    pass


class AuthorRead(AuthorBase):
    model_config = ConfigDict(from_attributes=True)

    id: Optional[int] = None
