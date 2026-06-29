from pathlib import Path
from typing import Optional
from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from ..database import get_db
from ..repositories import book as repo
from ..schemas.book import BookCreate, BookUpdate, PageRequest

router = APIRouter(prefix="/books", tags=["Book UI"])
_tpl = Jinja2Templates(directory=str(Path(__file__).parent.parent / "templates"))


@router.get("/", response_class=HTMLResponse)
def list_view(
    request: Request,
    page: int = 0,
    size: int = 20,
    title: Optional[str] = None,
    summary: Optional[str] = None,
    extractFileName: Optional[str] = None,
    extractContentType: Optional[str] = None,
    db: Session = Depends(get_db),
):
    items, total = repo.search(
        db, page=page, size=size,
        title=title,
        summary=summary,
        extractFileName=extractFileName,
        extractContentType=extractContentType,
    )
    total_pages = max(1, (total + size - 1) // size)
    search = {
        "title": title or "",
        "summary": summary or "",
        "extractFileName": extractFileName or "",
        "extractContentType": extractContentType or "",
    }
    return _tpl.TemplateResponse("book/list.html", {
        "request": request, "items": items, "total": total,
        "page": page, "size": size, "total_pages": total_pages,
        "search": search,
    })


@router.get("/new", response_class=HTMLResponse)
def new_form(request: Request):
    return _tpl.TemplateResponse("book/form.html", {"request": request, "obj": None})


@router.post("/new")
async def create_view(request: Request, db: Session = Depends(get_db)):
    raw = dict(await request.form())
    data = {k: (v.strip() if v.strip() else None) for k, v in raw.items()}
    obj_in = BookCreate(
        title=data.get("title"),
        summary=data.get("summary"),
        extractFileName=data.get("extractFileName"),
        extractContentType=data.get("extractContentType"),
        extractSize=(int(data["extractSize"]) if data.get("extractSize") else None),
        publicationDate=data.get("publicationDate"),
        bestSeller=(raw.get("bestSeller") == "on"),
        price=(float(data["price"]) if data.get("price") else None),
        authorId=(int(data["authorId"]) if data.get("authorId") else None),
        coAuthorId=(int(data["coAuthorId"]) if data.get("coAuthorId") else None),
    )
    repo.create(db, obj_in)
    return RedirectResponse(url="/books/", status_code=303)


@router.get("/{item_id}/edit", response_class=HTMLResponse)
def edit_form(item_id: int, request: Request, db: Session = Depends(get_db)):
    obj = repo.get(db, item_id)
    if not obj:
        return RedirectResponse(url="/books/", status_code=303)
    return _tpl.TemplateResponse("book/form.html", {"request": request, "obj": obj})


@router.post("/{item_id}/edit")
async def update_view(item_id: int, request: Request, db: Session = Depends(get_db)):
    raw = dict(await request.form())
    data = {k: (v.strip() if v.strip() else None) for k, v in raw.items()}
    obj_in = BookUpdate(
        title=data.get("title"),
        summary=data.get("summary"),
        extractFileName=data.get("extractFileName"),
        extractContentType=data.get("extractContentType"),
        extractSize=(int(data["extractSize"]) if data.get("extractSize") else None),
        publicationDate=data.get("publicationDate"),
        bestSeller=(raw.get("bestSeller") == "on"),
        price=(float(data["price"]) if data.get("price") else None),
        authorId=(int(data["authorId"]) if data.get("authorId") else None),
        coAuthorId=(int(data["coAuthorId"]) if data.get("coAuthorId") else None),
    )
    repo.update(db, item_id, obj_in)
    return RedirectResponse(url="/books/", status_code=303)


@router.post("/{item_id}/delete")
def delete_view(item_id: int, db: Session = Depends(get_db)):
    repo.delete(db, item_id)
    return RedirectResponse(url="/books/", status_code=303)
