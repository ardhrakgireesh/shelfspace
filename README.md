# ShelfSpace: Library Lending Service

A small library lending service in Python, built with clean layers and an in-memory store.

## Module layout

| File | Job |
|------|-----|
| `models.py` | Dataclasses: `Book`, `Copy`, `Loan` |
| `store.py` | In-memory repositories (`BookRepository`, `LoanRepository`) backed by dicts |
| `library_service.py` | Business rules: `checkout`, `return_copy`, and custom errors |
| `test_library_service.py` | pytest unit tests |

```
library_service.py  → business rules
        ↓ calls
     store.py       → storage only
        ↓ uses
     models.py      → data only
```

## Rules enforced

- Checkout picks a free copy and sets the due date 14 days out.
- Checkout with no free copy raises `NoCopyAvailableError`.
- Returning an unknown loan raises `LoanNotFoundError`.
- Returning a loan twice raises `LoanAlreadyReturnedError`.

## How to run the tests

```
pip install pytest
python -m pytest -v
```