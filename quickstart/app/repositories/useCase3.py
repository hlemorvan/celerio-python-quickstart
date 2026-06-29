from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_

from ..models.useCase3 import UseCase3
from ..schemas.useCase3 import UseCase3Create, UseCase3Update, PageRequest


def get(db: Session, id: int) -> Optional[UseCase3]:
    return db.query(UseCase3).filter(
        UseCase3.id1 == id
    ).first()


def get_page(
    db: Session,
    request: PageRequest = PageRequest(),
) -> Tuple[List[UseCase3], int]:
    q = db.query(UseCase3)
    total = q.count()
    items = q.offset(request.page * request.size).limit(request.size).all()
    return items, total


def search(
    db: Session,
    page: int = 0,
    size: int = 20,
    dummy: Optional[str] = None,
) -> Tuple[List[UseCase3], int]:
    q = db.query(UseCase3)
    if dummy:
        q = q.filter(UseCase3.dummy.ilike(f"%{dummy}%"))
    total = q.count()
    items = q.offset(page * size).limit(size).all()
    return items, total


def complete(db: Session, query: str, max_results: int = 10) -> List[UseCase3]:
    q = db.query(UseCase3)
    if query:
        q = q.filter(or_(
            UseCase3.dummy.ilike(f"%{query}%"),
        ))
    return q.limit(max_results).all()


def create(db: Session, obj_in: UseCase3Create) -> UseCase3:
    obj = UseCase3(**obj_in.model_dump(exclude_unset=True))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, id: int, obj_in: UseCase3Update) -> Optional[UseCase3]:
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
