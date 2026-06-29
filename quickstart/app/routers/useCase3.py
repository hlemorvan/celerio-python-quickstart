from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas.useCase3 import (
    UseCase3Create,
    UseCase3Update,
    UseCase3Read,
    PageRequest,
    PageResponse,
)
from ..repositories import useCase3 as repo

router = APIRouter(prefix="/useCase3s", tags=["UseCase3"])


@router.get("/{id}", response_model=UseCase3Read)
def get_useCase3(id: int, db: Session = Depends(get_db)):
    obj = repo.get(db, id)
    if not obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="UseCase3 not found")
    return obj


@router.post("/page", response_model=PageResponse[UseCase3Read])
def get_page(request: PageRequest, db: Session = Depends(get_db)):
    items, total = repo.get_page(db, request=request)
    pages = (total + request.size - 1) // request.size if request.size else 1
    return PageResponse(content=items, total_elements=total, total_pages=pages)


@router.post("/complete")
def complete(body: dict, db: Session = Depends(get_db)):
    query = body.get("query", "")
    max_results = body.get("maxResults", 10)
    return repo.complete(db, query, max_results)


@router.post("", response_model=UseCase3Read, status_code=status.HTTP_201_CREATED)
def create_useCase3(obj_in: UseCase3Create, db: Session = Depends(get_db)):
    return repo.create(db, obj_in)


@router.put("/{id}", response_model=UseCase3Read)
def update_useCase3(id: int, obj_in: UseCase3Update, db: Session = Depends(get_db)):
    obj = repo.update(db, id, obj_in)
    if not obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="UseCase3 not found")
    return obj


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_useCase3(id: int, db: Session = Depends(get_db)):
    if not repo.delete(db, id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="UseCase3 not found")
