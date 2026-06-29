from pathlib import Path
from typing import Optional
from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from ..database import get_db
from ..repositories import passport as repo
from ..schemas.passport import PassportCreate, PassportUpdate, PageRequest

router = APIRouter(prefix="/passports", tags=["Passport UI"])
_tpl = Jinja2Templates(directory=str(Path(__file__).parent.parent / "templates"))


@router.get("/", response_class=HTMLResponse)
def list_view(
    request: Request,
    page: int = 0,
    size: int = 20,
    passportNumber: Optional[str] = None,
    db: Session = Depends(get_db),
):
    items, total = repo.search(
        db, page=page, size=size,
        passportNumber=passportNumber,
    )
    total_pages = max(1, (total + size - 1) // size)
    search = {
        "passportNumber": passportNumber or "",
    }
    return _tpl.TemplateResponse("passport/list.html", {
        "request": request, "items": items, "total": total,
        "page": page, "size": size, "total_pages": total_pages,
        "search": search,
    })


@router.get("/new", response_class=HTMLResponse)
def new_form(request: Request):
    return _tpl.TemplateResponse("passport/form.html", {"request": request, "obj": None})


@router.post("/new")
async def create_view(request: Request, db: Session = Depends(get_db)):
    raw = dict(await request.form())
    data = {k: (v.strip() if v.strip() else None) for k, v in raw.items()}
    obj_in = PassportCreate(
        passportNumber=data.get("passportNumber"),
        expirationDate=data.get("expirationDate"),
        holderId=(int(data["holderId"]) if data.get("holderId") else None),
    )
    repo.create(db, obj_in)
    return RedirectResponse(url="/passports/", status_code=303)


@router.get("/{item_id}/edit", response_class=HTMLResponse)
def edit_form(item_id: int, request: Request, db: Session = Depends(get_db)):
    obj = repo.get(db, item_id)
    if not obj:
        return RedirectResponse(url="/passports/", status_code=303)
    return _tpl.TemplateResponse("passport/form.html", {"request": request, "obj": obj})


@router.post("/{item_id}/edit")
async def update_view(item_id: int, request: Request, db: Session = Depends(get_db)):
    raw = dict(await request.form())
    data = {k: (v.strip() if v.strip() else None) for k, v in raw.items()}
    obj_in = PassportUpdate(
        passportNumber=data.get("passportNumber"),
        expirationDate=data.get("expirationDate"),
        holderId=(int(data["holderId"]) if data.get("holderId") else None),
    )
    repo.update(db, item_id, obj_in)
    return RedirectResponse(url="/passports/", status_code=303)


@router.post("/{item_id}/delete")
def delete_view(item_id: int, db: Session = Depends(get_db)):
    repo.delete(db, item_id)
    return RedirectResponse(url="/passports/", status_code=303)
