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


class UserBase(BaseModel):
    login: Optional[str] = None
    password: Optional[str] = None
    email: Optional[str] = None
    isEnabled: Optional[bool] = None
    civility: Optional[str] = None
    countryCode: Optional[str] = None
    firstName: Optional[str] = None
    lastName: Optional[str] = None
    creationDate: Optional[datetime] = None
    creationAuthor: Optional[str] = None
    lastModificationDate: Optional[datetime] = None
    lastModificationAuthor: Optional[str] = None
    version: Optional[int] = None
    id: Optional[int] = None


class UserCreate(UserBase):
    pass


class UserUpdate(UserBase):
    pass


class UserRead(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: Optional[int] = None
