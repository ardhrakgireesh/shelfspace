from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from store import BookRepository, LoanRepository
from seed import seed_library
from library_service import (
    LibraryService,
    NoCopyAvailableError,
    LoanNotFoundError,
    LoanAlreadyReturnedError,
)

app = FastAPI(title="ShelfSpace API")

# --- set up the library (same pieces as Week 1) ---
book_repo = BookRepository()
loan_repo = LoanRepository()
service = LibraryService(book_repo, loan_repo)

# --- put the 20 books in ---
seed_library(book_repo)


class CheckoutRequest(BaseModel):
    isbn: str
    borrower_name: str


@app.get("/")
def home():
    return {"message": "ShelfSpace is running"}


@app.get("/books")
def list_books():
    return service.list_books()


@app.get("/books/search")
def search_books(q: str):
    return service.search_books(q)


@app.post("/checkout")
def checkout(request: CheckoutRequest):
    try:
        return service.checkout(request.isbn, request.borrower_name)
    except NoCopyAvailableError as error:
        raise HTTPException(status_code=409, detail=str(error))


@app.post("/return/{loan_id}")
def return_copy(loan_id: int):
    try:
        return service.return_copy(loan_id)
    except LoanNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))
    except LoanAlreadyReturnedError as error:
        raise HTTPException(status_code=409, detail=str(error))


@app.get("/loans/{loan_id}")
def get_loan(loan_id: int):
    try:
        return service.get_loan(loan_id)
    except LoanNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))