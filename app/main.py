from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.analyzer import summarize_codebase

app = FastAPI(title="코드베이스 한눈에")
BASE_DIR = Path(__file__).resolve().parent.parent

app.mount("/static", StaticFiles(directory=BASE_DIR / "app" / "static"), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "app" / "templates"))


@app.get("/", response_class=HTMLResponse)
def home(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "summary": None,
            "base_path": str(BASE_DIR),
        },
    )


@app.post("/analyze", response_class=HTMLResponse)
def analyze(request: Request, base_path: str = Form(...)) -> HTMLResponse:
    summary = summarize_codebase(base_path)
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "summary": summary,
            "base_path": base_path,
        },
    )
