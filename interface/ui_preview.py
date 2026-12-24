from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from interface.interface.home import get_home_html
from interface.interface.workout import get_workout_html
from interface.interface.summary import get_summary_html

STATIC_DIR = Path(__file__).resolve().parent / "gifmophong"

app = FastAPI(title="Smurf Fitness (UI Preview)", description="preview the interface without needing a camera")
if STATIC_DIR.is_dir():
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

@app.get("/", response_class=HTMLResponse)
def home() -> HTMLResponse:
    return HTMLResponse(get_home_html())


@app.get("/workout", response_class=HTMLResponse)
def workout() -> HTMLResponse:
    return HTMLResponse(get_workout_html())


@app.get("/summary", response_class=HTMLResponse)
def summary() -> HTMLResponse:
    return HTMLResponse(get_summary_html())
