# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

core-api-and-ui

## Roadmap

### core-api-and-ui — Core API and UI skeleton

Status: done

Acceptance:
- FastAPI /search endpoint returns results for given username
- React UI can query API and display results
- Install instructions and tests exist

Implementation: `app/main.py`, `ui/index.html`

Tests: `tests/test_api.py`

### search-site-filter — Optional site filter and input validation on /search

Status: in_progress

Acceptance:
- GET /search?site=<name> returns only that configured site (case-insensitive)
- Unknown site name returns 404 instead of an empty list
- Whitespace-only username returns 422

Implementation: `app/main.py`

Tests: `tests/test_api.py`

