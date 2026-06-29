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


class PassportBase(BaseModel):
    passportNumber: Optional[str] = None
    expirationDate: Optional[date] = None
    holderId: Optional[int] = None


class PassportCreate(PassportBase):
    pass


class PassportUpdate(PassportBase):
    pass


class PassportRead(PassportBase):
    model_config = ConfigDict(from_attributes=True)

    id: Optional[int] = None
