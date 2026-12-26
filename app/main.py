from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.clock import today
from app.store import all_releases, find_release
from app.users import USERS, User, current_user
from app.views import release_view

STATIC = Path(__file__).parent / "static"

app = FastAPI(title="Programme Pulse")


@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "today": today().isoformat()}


@app.get("/api/users")
def users() -> list[dict]:
    return [{"id": u.id, "name": u.name} for u in USERS.values()]


@app.get("/api/releases")
def list_releases(user: User = Depends(current_user)) -> list[dict]:
    return [release_view(r, user) for r in all_releases()]


@app.get("/api/releases/{release_id}")
def get_release(release_id: str, user: User = Depends(current_user)) -> dict:
    release = find_release(release_id)
    if release is None:
        raise HTTPException(status_code=404, detail="Release not found")
    return release_view(release, user)


@app.get("/", include_in_schema=False)
def index() -> FileResponse:
    return FileResponse(STATIC / "index.html")


app.mount("/static", StaticFiles(directory=STATIC), name="static")
