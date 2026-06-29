from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_

from ..models.role import Role
from ..schemas.role import RoleCreate, RoleUpdate, PageRequest


def get(db: Session, id: int) -> Optional[Role]:
    return db.query(Role).filter(
        Role.id == id
    ).first()


def get_page(
    db: Session,
    request: PageRequest = PageRequest(),
) -> Tuple[List[Role], int]:
    q = db.query(Role)
    total = q.count()
    items = q.offset(request.page * request.size).limit(request.size).all()
    return items, total


def search(
    db: Session,
    page: int = 0,
    size: int = 20,
    roleName: Optional[str] = None,
) -> Tuple[List[Role], int]:
    q = db.query(Role)
    if roleName:
        q = q.filter(Role.roleName.ilike(f"%{roleName}%"))
    total = q.count()
    items = q.offset(page * size).limit(size).all()
    return items, total


def complete(db: Session, query: str, max_results: int = 10) -> List[Role]:
    q = db.query(Role)
    if query:
        q = q.filter(or_(
            Role.roleName.ilike(f"%{query}%"),
        ))
    return q.limit(max_results).all()


def create(db: Session, obj_in: RoleCreate) -> Role:
    obj = Role(**obj_in.model_dump(exclude_unset=True))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, id: int, obj_in: RoleUpdate) -> Optional[Role]:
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
