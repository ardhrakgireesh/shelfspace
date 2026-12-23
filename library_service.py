from datetime import date, timedelta

from models import Loan


class NoCopyAvailableError(Exception):
    """Raised when every copy of a book is already borrowed."""


class LoanNotFoundError(Exception):
    """Raised when a loan ID does not exist."""


class LoanAlreadyReturnedError(Exception):
    """Raised when a loan has already been returned."""


class LibraryService:
    def __init__(self, book_repo, loan_repo):
        self.book_repo = book_repo
        self.loan_repo = loan_repo

    def checkout(self, isbn, borrower_name):
        copies = self.book_repo.list_copies(isbn)

        free_copy = None
        for copy in copies:
            if copy.is_available:
                free_copy = copy
                break

        if free_copy is None:
            raise NoCopyAvailableError(f"No copy available for ISBN {isbn}")

        free_copy.is_available = False

        loan = Loan(
            loan_id=len(self.loan_repo.list()) + 1,
            copy=free_copy,
            borrower_name=borrower_name,
            due_date=date.today() + timedelta(days=14),
        )
        self.loan_repo.add(loan)
        return loan

    def return_copy(self, loan_id):
        loan = self.loan_repo.get(loan_id)

        if loan is None:
            raise LoanNotFoundError(f"Loan {loan_id} not found")

        if loan.returned:
            raise LoanAlreadyReturnedError(f"Loan {loan_id} was already returned")

        loan.returned = True
        loan.copy.is_available = True
        return loan

    def get_loan(self, loan_id):
        loan = self.loan_repo.get(loan_id)
        if loan is None:
            raise LoanNotFoundError(f"Loan {loan_id} not found")
        return loan

    def list_books(self):
        return self.book_repo.list_books()

    def search_books(self, query):
        q = query.strip().lower()
        if q == "":
            return []

        scored = []
        for book in self.book_repo.list_books():
            title = book.title.lower()
            author = book.author.lower()

            score = 0
            if title == q:
                score += 10      # exact title match
            if q in title:
                score += 5       # title contains the word
            if q in author:
                score += 3       # author contains the word

            if score > 0:
                scored.append((score, book))

        # sort by score, biggest first
        ranked = sorted(scored, key=lambda pair: pair[0], reverse=True)

        # keep only the top 10 books
        return [book for score, book in ranked[:10]]