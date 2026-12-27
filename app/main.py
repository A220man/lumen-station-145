from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "..", "data")
SITES_FILE = os.path.join(DATA_DIR, "sites.json")

app = FastAPI(title="Lumen Station API")

# Serve static UI files
app.mount("/ui", StaticFiles(directory=os.path.join(BASE_DIR, "..", "ui")), name="ui")

def load_sites():
    with open(SITES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

@app.get("/search")
async def search(
    username: str = Query(..., description="Username to search for"),
    site: Optional[str] = Query(
        None, description="Optional site name filter (case-insensitive)"
    ),
):
    """
    Search for a username across configured sites.
    Returns a list of site entries with placeholder replaced.

    When ``site`` is given, only the matching configured site is returned.
    An unknown site name yields 404 instead of an empty result list.
    """
    username = username.strip()
    if not username:
        raise HTTPException(status_code=422, detail="username must not be blank")

    sites = load_sites()
    if site is not None:
        wanted = site.strip().lower()
        if not wanted:
            # whitespace-only or empty site name: treat as no filter
            pass
        else:
            sites = [entry for entry in sites if entry["name"].lower() == wanted]
            if not sites:
                raise HTTPException(status_code=404, detail=f"unknown site: {site}")

    results = []
    for entry in sites:
        url = entry["url"].replace("{}", username)
        results.append({"name": entry["name"], "url": url})
    return {"username": username, "sites": results}

@app.get("/", response_class=HTMLResponse)
async def root():
    # Simple HTML page that redirects to UI
    return "<html><body><a href='/ui'>UI</a></body></html>"

