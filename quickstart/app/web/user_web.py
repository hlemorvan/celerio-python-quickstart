from pathlib import Path
from typing import Optional
from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from ..database import get_db
from ..repositories import user as repo
from ..schemas.user import UserCreate, UserUpdate, PageRequest

router = APIRouter(prefix="/users", tags=["User UI"])
_tpl = Jinja2Templates(directory=str(Path(__file__).parent.parent / "templates"))


@router.get("/", response_class=HTMLResponse)
def list_view(
    request: Request,
    page: int = 0,
    size: int = 20,
    login: Optional[str] = None,
    password: Optional[str] = None,
    email: Optional[str] = None,
    firstName: Optional[str] = None,
    lastName: Optional[str] = None,
    creationAuthor: Optional[str] = None,
    lastModificationAuthor: Optional[str] = None,
    db: Session = Depends(get_db),
):
    items, total = repo.search(
        db, page=page, size=size,
        login=login,
        password=password,
        email=email,
        firstName=firstName,
        lastName=lastName,
        creationAuthor=creationAuthor,
        lastModificationAuthor=lastModificationAuthor,
    )
    total_pages = max(1, (total + size - 1) // size)
    search = {
        "login": login or "",
        "password": password or "",
        "email": email or "",
        "firstName": firstName or "",
        "lastName": lastName or "",
        "creationAuthor": creationAuthor or "",
        "lastModificationAuthor": lastModificationAuthor or "",
    }
    return _tpl.TemplateResponse("user/list.html", {
        "request": request, "items": items, "total": total,
        "page": page, "size": size, "total_pages": total_pages,
        "search": search,
    })


@router.get("/new", response_class=HTMLResponse)
def new_form(request: Request):
    return _tpl.TemplateResponse("user/form.html", {"request": request, "obj": None})


@router.post("/new")
async def create_view(request: Request, db: Session = Depends(get_db)):
    raw = dict(await request.form())
    data = {k: (v.strip() if v.strip() else None) for k, v in raw.items()}
    obj_in = UserCreate(
        login=data.get("login"),
        password=data.get("password"),
        email=data.get("email"),
        isEnabled=(raw.get("isEnabled") == "on"),
        civility=data.get("civility"),
        countryCode=data.get("countryCode"),
        firstName=data.get("firstName"),
        lastName=data.get("lastName"),
        creationDate=data.get("creationDate"),
        creationAuthor=data.get("creationAuthor"),
        lastModificationDate=data.get("lastModificationDate"),
        lastModificationAuthor=data.get("lastModificationAuthor"),
        version=(int(data["version"]) if data.get("version") else None),
    )
    repo.create(db, obj_in)
    return RedirectResponse(url="/users/", status_code=303)


@router.get("/{item_id}/edit", response_class=HTMLResponse)
def edit_form(item_id: int, request: Request, db: Session = Depends(get_db)):
    obj = repo.get(db, item_id)
    if not obj:
        return RedirectResponse(url="/users/", status_code=303)
    return _tpl.TemplateResponse("user/form.html", {"request": request, "obj": obj})


@router.post("/{item_id}/edit")
async def update_view(item_id: int, request: Request, db: Session = Depends(get_db)):
    raw = dict(await request.form())
    data = {k: (v.strip() if v.strip() else None) for k, v in raw.items()}
    obj_in = UserUpdate(
        login=data.get("login"),
        password=data.get("password"),
        email=data.get("email"),
        isEnabled=(raw.get("isEnabled") == "on"),
        civility=data.get("civility"),
        countryCode=data.get("countryCode"),
        firstName=data.get("firstName"),
        lastName=data.get("lastName"),
        creationDate=data.get("creationDate"),
        creationAuthor=data.get("creationAuthor"),
        lastModificationDate=data.get("lastModificationDate"),
        lastModificationAuthor=data.get("lastModificationAuthor"),
        version=(int(data["version"]) if data.get("version") else None),
    )
    repo.update(db, item_id, obj_in)
    return RedirectResponse(url="/users/", status_code=303)


@router.post("/{item_id}/delete")
def delete_view(item_id: int, db: Session = Depends(get_db)):
    repo.delete(db, item_id)
    return RedirectResponse(url="/users/", status_code=303)
