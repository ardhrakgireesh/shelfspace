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
        # 1. look through all copies of this book
        copies = self.book_repo.list_copies(isbn)

        # 2. find the first copy that is free
        free_copy = None
        for copy in copies:
            if copy.is_available:
                free_copy = copy
                break

        # 3. none free? stop with a clear error
        if free_copy is None:
            raise NoCopyAvailableError(f"No copy available for ISBN {isbn}")

        # 4. mark it as borrowed
        free_copy.is_available = False

        # 5. create the loan, due in 14 days
        loan = Loan(
            loan_id=len(self.loan_repo.list()) + 1,
            copy=free_copy,
            borrower_name=borrower_name,
            due_date=date.today() + timedelta(days=14),
        )
        self.loan_repo.add(loan)
        return loan

    def return_copy(self, loan_id):
        # 1. find the loan
        loan = self.loan_repo.get(loan_id)

        # 2. no such loan? stop with a clear error
        if loan is None:
            raise LoanNotFoundError(f"Loan {loan_id} not found")

        # 3. already returned? stop with a clear error
        if loan.returned:
            raise LoanAlreadyReturnedError(f"Loan {loan_id} was already returned")

        # 4. mark the loan returned and the copy free again
        loan.returned = True
        loan.copy.is_available = True
        return loan