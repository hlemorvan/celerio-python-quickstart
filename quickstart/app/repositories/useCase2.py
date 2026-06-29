from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_

from ..models.useCase2 import UseCase2
from ..schemas.useCase2 import UseCase2Create, UseCase2Update, PageRequest


def get(db: Session, id: int) -> Optional[UseCase2]:
    return db.query(UseCase2).filter(
        UseCase2.id == id
    ).first()


def get_page(
    db: Session,
    request: PageRequest = PageRequest(),
) -> Tuple[List[UseCase2], int]:
    q = db.query(UseCase2)
    total = q.count()
    items = q.offset(request.page * request.size).limit(request.size).all()
    return items, total


def search(
    db: Session,
    page: int = 0,
    size: int = 20,
    dummy: Optional[str] = None,
) -> Tuple[List[UseCase2], int]:
    q = db.query(UseCase2)
    if dummy:
        q = q.filter(UseCase2.dummy.ilike(f"%{dummy}%"))
    total = q.count()
    items = q.offset(page * size).limit(size).all()
    return items, total


def complete(db: Session, query: str, max_results: int = 10) -> List[UseCase2]:
    q = db.query(UseCase2)
    if query:
        q = q.filter(or_(
            UseCase2.id.ilike(f"%{query}%"),
            UseCase2.dummy.ilike(f"%{query}%"),
        ))
    return q.limit(max_results).all()


def create(db: Session, obj_in: UseCase2Create) -> UseCase2:
    obj = UseCase2(**obj_in.model_dump(exclude_unset=True))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, id: int, obj_in: UseCase2Update) -> Optional[UseCase2]:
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
