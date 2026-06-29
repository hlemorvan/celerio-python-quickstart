from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_

from ..models.passport import Passport
from ..schemas.passport import PassportCreate, PassportUpdate, PageRequest


def get(db: Session, id: int) -> Optional[Passport]:
    return db.query(Passport).filter(
        Passport.id == id
    ).first()


def get_page(
    db: Session,
    request: PageRequest = PageRequest(),
) -> Tuple[List[Passport], int]:
    q = db.query(Passport)
    total = q.count()
    items = q.offset(request.page * request.size).limit(request.size).all()
    return items, total


def search(
    db: Session,
    page: int = 0,
    size: int = 20,
    passportNumber: Optional[str] = None,
) -> Tuple[List[Passport], int]:
    q = db.query(Passport)
    if passportNumber:
        q = q.filter(Passport.passportNumber.ilike(f"%{passportNumber}%"))
    total = q.count()
    items = q.offset(page * size).limit(size).all()
    return items, total


def complete(db: Session, query: str, max_results: int = 10) -> List[Passport]:
    q = db.query(Passport)
    if query:
        q = q.filter(or_(
            Passport.passportNumber.ilike(f"%{query}%"),
        ))
    return q.limit(max_results).all()


def create(db: Session, obj_in: PassportCreate) -> Passport:
    obj = Passport(**obj_in.model_dump(exclude_unset=True))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, id: int, obj_in: PassportUpdate) -> Optional[Passport]:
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
