"""HTTP API exposing the fresher job search feed."""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from jobfeed.feed import load, search

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT_DIR / "data" / "jobs.json"
INDEX_PATH = ROOT_DIR / "index.html"

app = FastAPI(title="Job Feed API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/")
def index():
    """Serve the mobile-first fresher job feed page."""
    return FileResponse(str(INDEX_PATH))


@app.get("/data/jobs.json")
def jobs_json():
    """Serve raw jobs.json for the static frontend."""
    return FileResponse(str(DATA_PATH), media_type="application/json")


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = None,
    q: Optional[str] = None,
    fresher_only: bool = True,
):
    """Return filtered jobs sorted newest first."""
    jobs = load(str(DATA_PATH))
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
