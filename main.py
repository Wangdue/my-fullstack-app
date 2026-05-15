from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()

# 정적 파일(css, js, 이미지) 폴더 연결
app.mount("/static", StaticFiles(directory="static"), name="static")

# HTML 템플릿 폴더 연결
templates = Jinja2Templates(directory="templates")

# 임시 메모 저장소 (나중에 DB로 교체)
notes = []


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"notes": notes}
    )


@app.post("/add", response_class=HTMLResponse)
async def add_note(request: Request, note: str = Form(...)):
    notes.append(note)
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"notes": notes}
    )