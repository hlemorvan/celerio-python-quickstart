from pathlib import Path
from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from ..database import get_db
from ..repositories import useCase2 as repo
from ..schemas.useCase2 import UseCase2Create, UseCase2Update, PageRequest

router = APIRouter(prefix="/useCase2s", tags=["UseCase2 UI"])
_tpl = Jinja2Templates(directory=str(Path(__file__).parent.parent / "templates"))


@router.get("/", response_class=HTMLResponse)
def list_view(request: Request, page: int = 0, size: int = 20, q: str = "", db: Session = Depends(get_db)):
    if q:
        items = repo.complete(db, q, max_results=size)
        total = len(items)
        total_pages = 1
    else:
        items, total = repo.get_page(db, request=PageRequest(page=page, size=size))
        total_pages = max(1, (total + size - 1) // size)
    return _tpl.TemplateResponse("useCase2/list.html", {
        "request": request, "items": items, "total": total,
        "page": page, "size": size, "total_pages": total_pages,
        "search_query": q,
    })


@router.get("/new", response_class=HTMLResponse)
def new_form(request: Request):
    return _tpl.TemplateResponse("useCase2/form.html", {"request": request, "obj": None})


@router.post("/new")
async def create_view(request: Request, db: Session = Depends(get_db)):
    raw = dict(await request.form())
    data = {k: (v.strip() if v.strip() else None) for k, v in raw.items()}
    obj_in = UseCase2Create(
        dummy=data.get("dummy"),
    )
    repo.create(db, obj_in)
    return RedirectResponse(url="/useCase2s/", status_code=303)


@router.get("/{item_id}/edit", response_class=HTMLResponse)
def edit_form(item_id: int, request: Request, db: Session = Depends(get_db)):
    obj = repo.get(db, item_id)
    if not obj:
        return RedirectResponse(url="/useCase2s/", status_code=303)
    return _tpl.TemplateResponse("useCase2/form.html", {"request": request, "obj": obj})


@router.post("/{item_id}/edit")
async def update_view(item_id: int, request: Request, db: Session = Depends(get_db)):
    raw = dict(await request.form())
    data = {k: (v.strip() if v.strip() else None) for k, v in raw.items()}
    obj_in = UseCase2Update(
        dummy=data.get("dummy"),
    )
    repo.update(db, item_id, obj_in)
    return RedirectResponse(url="/useCase2s/", status_code=303)


@router.post("/{item_id}/delete")
def delete_view(item_id: int, db: Session = Depends(get_db)):
    repo.delete(db, item_id)
    return RedirectResponse(url="/useCase2s/", status_code=303)
