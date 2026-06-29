from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_

from ..models.author import Author
from ..schemas.author import AuthorCreate, AuthorUpdate, PageRequest


def get(db: Session, id: int) -> Optional[Author]:
    return db.query(Author).filter(
        Author.id == id
    ).first()


def get_page(
    db: Session,
    request: PageRequest = PageRequest(),
) -> Tuple[List[Author], int]:
    q = db.query(Author)
    total = q.count()
    items = q.offset(request.page * request.size).limit(request.size).all()
    return items, total


def search(
    db: Session,
    page: int = 0,
    size: int = 20,
    lastName: Optional[str] = None,
    firstName: Optional[str] = None,
    email: Optional[str] = None,
) -> Tuple[List[Author], int]:
    q = db.query(Author)
    if lastName:
        q = q.filter(Author.lastName.ilike(f"%{lastName}%"))
    if firstName:
        q = q.filter(Author.firstName.ilike(f"%{firstName}%"))
    if email:
        q = q.filter(Author.email.ilike(f"%{email}%"))
    total = q.count()
    items = q.offset(page * size).limit(size).all()
    return items, total


def complete(db: Session, query: str, max_results: int = 10) -> List[Author]:
    q = db.query(Author)
    if query:
        q = q.filter(or_(
            Author.lastName.ilike(f"%{query}%"),
            Author.firstName.ilike(f"%{query}%"),
            Author.email.ilike(f"%{query}%"),
        ))
    return q.limit(max_results).all()


def create(db: Session, obj_in: AuthorCreate) -> Author:
    obj = Author(**obj_in.model_dump(exclude_unset=True))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, id: int, obj_in: AuthorUpdate) -> Optional[Author]:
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
