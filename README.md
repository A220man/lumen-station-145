# lumen-station-145 — Ryan Vo

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


Current version: `1.6.0`.

Implemented so far:
- FastAPI `/search` endpoint returns candidate profile URLs for a username
- Optional `?site=<name>` filter (case-insensitive); unknown site -> 404
- Static HTML UI at `/ui` that queries the API and lists results

Not implemented yet (see PLAN.md): actual account-existence probing, TLS options,
tag-based usernames, UI site filter.

Maintainer: Ryan Vo <ryandtvo@gmail.com>

## Run

```
pip install -e .
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/ui

## Test

```
python3 -m pytest tests -q
```
