from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_

from ..models.useCase1 import UseCase1
from ..schemas.useCase1 import UseCase1Create, UseCase1Update, PageRequest


def get(db: Session, id: int) -> Optional[UseCase1]:
    return db.query(UseCase1).filter(
        UseCase1.id1 == id
    ).first()


def get_page(
    db: Session,
    request: PageRequest = PageRequest(),
) -> Tuple[List[UseCase1], int]:
    q = db.query(UseCase1)
    total = q.count()
    items = q.offset(request.page * request.size).limit(request.size).all()
    return items, total


def search(
    db: Session,
    page: int = 0,
    size: int = 20,
    dummy: Optional[str] = None,
) -> Tuple[List[UseCase1], int]:
    q = db.query(UseCase1)
    if dummy:
        q = q.filter(UseCase1.dummy.ilike(f"%{dummy}%"))
    total = q.count()
    items = q.offset(page * size).limit(size).all()
    return items, total


def complete(db: Session, query: str, max_results: int = 10) -> List[UseCase1]:
    q = db.query(UseCase1)
    if query:
        q = q.filter(or_(
            UseCase1.dummy.ilike(f"%{query}%"),
        ))
    return q.limit(max_results).all()


def create(db: Session, obj_in: UseCase1Create) -> UseCase1:
    obj = UseCase1(**obj_in.model_dump(exclude_unset=True))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, id: int, obj_in: UseCase1Update) -> Optional[UseCase1]:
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
