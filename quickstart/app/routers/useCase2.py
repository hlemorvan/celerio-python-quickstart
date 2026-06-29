from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas.useCase2 import (
    UseCase2Create,
    UseCase2Update,
    UseCase2Read,
    PageRequest,
    PageResponse,
)
from ..repositories import useCase2 as repo

router = APIRouter(prefix="/useCase2s", tags=["UseCase2"])


@router.get("/{id}", response_model=UseCase2Read)
def get_useCase2(id: int, db: Session = Depends(get_db)):
    obj = repo.get(db, id)
    if not obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="UseCase2 not found")
    return obj


@router.post("/page", response_model=PageResponse[UseCase2Read])
def get_page(request: PageRequest, db: Session = Depends(get_db)):
    items, total = repo.get_page(db, request=request)
    pages = (total + request.size - 1) // request.size if request.size else 1
    return PageResponse(content=items, total_elements=total, total_pages=pages)


@router.post("/complete")
def complete(body: dict, db: Session = Depends(get_db)):
    query = body.get("query", "")
    max_results = body.get("maxResults", 10)
    return repo.complete(db, query, max_results)


@router.post("", response_model=UseCase2Read, status_code=status.HTTP_201_CREATED)
def create_useCase2(obj_in: UseCase2Create, db: Session = Depends(get_db)):
    return repo.create(db, obj_in)


@router.put("/{id}", response_model=UseCase2Read)
def update_useCase2(id: int, obj_in: UseCase2Update, db: Session = Depends(get_db)):
    obj = repo.update(db, id, obj_in)
    if not obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="UseCase2 not found")
    return obj


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_useCase2(id: int, db: Session = Depends(get_db)):
    if not repo.delete(db, id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="UseCase2 not found")
