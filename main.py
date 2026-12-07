
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query
from fastapi.responses import RedirectResponse

from jobfeed.feed import load, search


DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"

app = FastAPI(
    title="Beep Job Feed API",
    description=(
        "Search and filter job listings by city, role "
        "and fresher eligibility."
    ),
    version="1.0.0",
)

JOBS = load(DATA_PATH)


@app.get("/", include_in_schema=False)
def home():
    return RedirectResponse(url="/docs")


@app.get("/health", tags=["Health"])
def health_check():
    """Check whether the API is running."""
    return {"status": "healthy"}


@app.get("/jobs", tags=["Jobs"])
def get_jobs(
    city: Optional[str] = Query(
        default=None,
        description="Filter by city, e.g. Pune",
    ),
    q: Optional[str] = Query(
        default=None,
        description="Search job titles, e.g. analyst",
    ),
    fresher_only: bool = Query(
        default=True,
        description="Return only fresher-eligible jobs",
    ),
):
    """Return matching job listings, sorted newest first."""
    return search(
        JOBS,
        city=city,
        role_contains=q,
        fresher_only=fresher_only,
    )
