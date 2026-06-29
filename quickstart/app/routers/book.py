from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas.book import (
    BookCreate,
    BookUpdate,
    BookRead,
    PageRequest,
    PageResponse,
)
from ..repositories import book as repo

router = APIRouter(prefix="/books", tags=["Book"])


@router.get("/{id}", response_model=BookRead)
def get_book(id: int, db: Session = Depends(get_db)):
    obj = repo.get(db, id)
    if not obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return obj


@router.post("/page", response_model=PageResponse[BookRead])
def get_page(request: PageRequest, db: Session = Depends(get_db)):
    items, total = repo.get_page(db, request=request)
    pages = (total + request.size - 1) // request.size if request.size else 1
    return PageResponse(content=items, total_elements=total, total_pages=pages)


@router.post("/complete")
def complete(body: dict, db: Session = Depends(get_db)):
    query = body.get("query", "")
    max_results = body.get("maxResults", 10)
    return repo.complete(db, query, max_results)


@router.post("", response_model=BookRead, status_code=status.HTTP_201_CREATED)
def create_book(obj_in: BookCreate, db: Session = Depends(get_db)):
    return repo.create(db, obj_in)


@router.put("/{id}", response_model=BookRead)
def update_book(id: int, obj_in: BookUpdate, db: Session = Depends(get_db)):
    obj = repo.update(db, id, obj_in)
    if not obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return obj


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(id: int, db: Session = Depends(get_db)):
    if not repo.delete(db, id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
