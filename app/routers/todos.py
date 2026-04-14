from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from sqlmodel import select
from app.database import SessionDep
from app.models import *
from app.auth import AuthDep
from . import templates

todos_router = APIRouter()

@todos_router.get("/todos", response_class=HTMLResponse)
async def todos(
    request: Request,
    user: AuthDep,
    db: SessionDep
):
    user_todos = db.exec(select(Todo).where(Todo.user_id == user.id)).all()
    return templates.TemplateResponse(
        request=request,
        name="todos.html",
        context={
            "user": user,
            "todos": user_todos
        }
    )