import pytest

from models import Book, Copy
from store import BookRepository, LoanRepository
from library_service import (
    LibraryService,
    NoCopyAvailableError,
    LoanNotFoundError,
    LoanAlreadyReturnedError,
)


@pytest.fixture
def service():
    """Builds a fresh library with 1 book and 1 copy for every test."""
    books = BookRepository()
    loans = LoanRepository()
    book = Book("123", "Python 101", "Ardhra")
    books.add_book(book)
    books.add_copy(Copy(1, book))
    return LibraryService(books, loans)


def test_checkout_success(service):
    loan = service.checkout("123", "Anu")
    assert loan.borrower_name == "Anu"
    assert loan.copy.is_available is False
    assert loan.returned is False


def test_checkout_no_copy_available(service):
    service.checkout("123", "Anu")          # takes the only copy
    with pytest.raises(NoCopyAvailableError):
        service.checkout("123", "Ravi")     # nothing left


def test_return_success(service):
    loan = service.checkout("123", "Anu")
    service.return_copy(loan.loan_id)
    assert loan.returned is True
    assert loan.copy.is_available is True


def test_return_already_returned(service):
    loan = service.checkout("123", "Anu")
    service.return_copy(loan.loan_id)
    with pytest.raises(LoanAlreadyReturnedError):
        service.return_copy(loan.loan_id)


def test_return_bad_loan_id(service):
    with pytest.raises(LoanNotFoundError):
        service.return_copy(999)