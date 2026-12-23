# ShelfSpace: Library Lending Service

A library lending service in Python with layered code, an in-memory store, a REST API (FastAPI) and ranked book search.

## Module layout

| File | Job |
|------|-----|
| `models.py` | Dataclasses: `Book`, `Copy`, `Loan` |
| `store.py` | In-memory repositories backed by dicts |
| `library_service.py` | Business rules: checkout, return, loan lookup, ranked search |
| `seed.py` | 20 sample books used by the API |
| `api.py` | FastAPI endpoints; maps service errors to HTTP status codes |
| `test_library_service.py` | Week 1 unit tests for the service |
| `test_api.py` | Week 2 API tests using FastAPI's `TestClient` |

```
api.py → library_service.py → store.py → models.py
```

## Run the API

```
pip install fastapi uvicorn httpx pytest
python -m uvicorn api:app --reload
```

Open http://127.0.0.1:8000/docs to try every endpoint in the browser.

## Endpoints

| Method | Path | What it does | Errors |
|--------|------|--------------|--------|
| GET | `/books` | List all books | |
| GET | `/books/search?q=python` | Top 10 books ranked by relevance | |
| POST | `/checkout` | Borrow a book | 409 if no copy is available |
| POST | `/return/{loan_id}` | Return a book | 404 unknown loan, 409 already returned |
| GET | `/loans/{loan_id}` | Look up a loan | 404 unknown loan |

### Example requests

Checkout:

```
POST /checkout
{"isbn": "1002", "borrower_name": "Anu"}
```

No copies left:

```
409
{"detail": "No copy available for ISBN 1002"}
```

Unknown loan:

```
GET /loans/999
404
{"detail": "Loan 999 not found"}
```

## Search ranking

Each book is scored (case-insensitive):

- +10 exact title match
- +5 title contains the query
- +3 author contains the query

Books are sorted by score (highest first) and the top 10 are returned.
For `q=python`, the book titled "Python" comes first.

## Run the tests

```
python -m pytest -v
```