from typing import Optional, List, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_

from ..models.user import User
from ..schemas.user import UserCreate, UserUpdate, PageRequest


def get(db: Session, id: int) -> Optional[User]:
    return db.query(User).filter(
        User.id == id
    ).first()


def get_page(
    db: Session,
    request: PageRequest = PageRequest(),
) -> Tuple[List[User], int]:
    q = db.query(User)
    total = q.count()
    items = q.offset(request.page * request.size).limit(request.size).all()
    return items, total


def search(
    db: Session,
    page: int = 0,
    size: int = 20,
    login: Optional[str] = None,
    password: Optional[str] = None,
    email: Optional[str] = None,
    firstName: Optional[str] = None,
    lastName: Optional[str] = None,
    creationAuthor: Optional[str] = None,
    lastModificationAuthor: Optional[str] = None,
) -> Tuple[List[User], int]:
    q = db.query(User)
    if login:
        q = q.filter(User.login.ilike(f"%{login}%"))
    if password:
        q = q.filter(User.password.ilike(f"%{password}%"))
    if email:
        q = q.filter(User.email.ilike(f"%{email}%"))
    if firstName:
        q = q.filter(User.firstName.ilike(f"%{firstName}%"))
    if lastName:
        q = q.filter(User.lastName.ilike(f"%{lastName}%"))
    if creationAuthor:
        q = q.filter(User.creationAuthor.ilike(f"%{creationAuthor}%"))
    if lastModificationAuthor:
        q = q.filter(User.lastModificationAuthor.ilike(f"%{lastModificationAuthor}%"))
    total = q.count()
    items = q.offset(page * size).limit(size).all()
    return items, total


def complete(db: Session, query: str, max_results: int = 10) -> List[User]:
    q = db.query(User)
    if query:
        q = q.filter(or_(
            User.login.ilike(f"%{query}%"),
            User.password.ilike(f"%{query}%"),
            User.email.ilike(f"%{query}%"),
            User.firstName.ilike(f"%{query}%"),
            User.lastName.ilike(f"%{query}%"),
            User.creationAuthor.ilike(f"%{query}%"),
            User.lastModificationAuthor.ilike(f"%{query}%"),
        ))
    return q.limit(max_results).all()


def create(db: Session, obj_in: UserCreate) -> User:
    obj = User(**obj_in.model_dump(exclude_unset=True))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


def update(db: Session, id: int, obj_in: UserUpdate) -> Optional[User]:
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
