from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_

from ..models.book import Book
from ..schemas.book import BookCreate, BookUpdate, PageRequest


def get(db: Session, id: int) -> Optional[Book]:
    return db.query(Book).filter(
        Book.id == id
    ).first()


def get_page(
    db: Session,
    request: PageRequest = PageRequest(),
) -> Tuple[List[Book], int]:
    q = db.query(Book)
    total = q.count()
    items = q.offset(request.page * request.size).limit(request.size).all()
    return items, total


def search(
    db: Session,
    page: int = 0,
    size: int = 20,
    title: Optional[str] = None,
    summary: Optional[str] = None,
    extractFileName: Optional[str] = None,
    extractContentType: Optional[str] = None,
) -> Tuple[List[Book], int]:
    q = db.query(Book)
    if title:
        q = q.filter(Book.title.ilike(f"%{title}%"))
    if summary:
        q = q.filter(Book.summary.ilike(f"%{summary}%"))
    if extractFileName:
        q = q.filter(Book.extractFileName.ilike(f"%{extractFileName}%"))
    if extractContentType:
        q = q.filter(Book.extractContentType.ilike(f"%{extractContentType}%"))
    total = q.count()
    items = q.offset(page * size).limit(size).all()
    return items, total


def complete(db: Session, query: str, max_results: int = 10) -> List[Book]:
    q = db.query(Book)
    if query:
        q = q.filter(or_(
            Book.title.ilike(f"%{query}%"),
            Book.summary.ilike(f"%{query}%"),
            Book.extractFileName.ilike(f"%{query}%"),
            Book.extractContentType.ilike(f"%{query}%"),
        ))
    return q.limit(max_results).all()


def create(db: Session, obj_in: BookCreate) -> Book:
    obj = Book(**obj_in.model_dump(exclude_unset=True))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, id: int, obj_in: BookUpdate) -> Optional[Book]:
    obj = get(db, id)
    if not obj:
        return None
    for field, value in obj_in.model_dump(exclude_unset=True).items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj


def delete(db: Session, id: int) -> bool:
    obj = get(db, id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True
