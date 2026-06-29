from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_

from ..models.project import Project
from ..schemas.project import ProjectCreate, ProjectUpdate, PageRequest


def get(db: Session, id: int) -> Optional[Project]:
    return db.query(Project).filter(
        Project.id == id
    ).first()


def get_page(
    db: Session,
    request: PageRequest = PageRequest(),
) -> Tuple[List[Project], int]:
    q = db.query(Project)
    total = q.count()
    items = q.offset(request.page * request.size).limit(request.size).all()
    return items, total


def search(
    db: Session,
    page: int = 0,
    size: int = 20,
    name: Optional[str] = None,
    url: Optional[str] = None,
) -> Tuple[List[Project], int]:
    q = db.query(Project)
    if name:
        q = q.filter(Project.name.ilike(f"%{name}%"))
    if url:
        q = q.filter(Project.url.ilike(f"%{url}%"))
    total = q.count()
    items = q.offset(page * size).limit(size).all()
    return items, total


def complete(db: Session, query: str, max_results: int = 10) -> List[Project]:
    q = db.query(Project)
    if query:
        q = q.filter(or_(
            Project.name.ilike(f"%{query}%"),
            Project.url.ilike(f"%{query}%"),
        ))
    return q.limit(max_results).all()


def create(db: Session, obj_in: ProjectCreate) -> Project:
    obj = Project(**obj_in.model_dump(exclude_unset=True))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, id: int, obj_in: ProjectUpdate) -> Optional[Project]:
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
