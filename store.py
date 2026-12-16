from models import Book, Copy, Loan


class BookRepository:
    def __init__(self):
        self._books = {}    # drawers labeled by isbn
        self._copies = {}   # drawers labeled by copy_id

    def add_book(self, book):
        self._books[book.isbn] = book

    def get_book(self, isbn):
        return self._books.get(isbn)

    def list_books(self):
        return list(self._books.values())

    def add_copy(self, copy):
        self._copies[copy.copy_id] = copy

    def get_copy(self, copy_id):
        return self._copies.get(copy_id)

    def list_copies(self, isbn):
        return [c for c in self._copies.values() if c.book.isbn == isbn]


class LoanRepository:
    def __init__(self):
        self._loans = {}    # drawers labeled by loan_id

    def add(self, loan):
        self._loans[loan.loan_id] = loan

    def get(self, loan_id):
        return self._loans.get(loan_id)

    def list(self):
        return list(self._loans.values())