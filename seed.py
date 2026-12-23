from models import Book, Copy

# (isbn, title, author)
BOOKS = [
    ("1001", "Python", "Anu Nair"),
    ("1002", "Python Basics", "Ardhra Gireesh"),
    ("1003", "Learning Python", "Ravi Kumar"),
    ("1004", "Advanced Python", "Maya Menon"),
    ("1005", "Python Cookbook", "Dev Kapoor"),
    ("1006", "Data Structures in Python", "Anu Nair"),
    ("1007", "Java Basics", "Ravi Kumar"),
    ("1008", "Learning Java", "Maya Menon"),
    ("1009", "Data Science Handbook", "Dev Kapoor"),
    ("1010", "Learning Data Science", "Priya Python"),
    ("1011", "Web Development Basics", "Ardhra Gireesh"),
    ("1012", "Learning Web Development", "Ravi Kumar"),
    ("1013", "Machine Learning Basics", "Maya Menon"),
    ("1014", "Deep Learning", "Dev Kapoor"),
    ("1015", "Introduction to Algorithms", "Anu Nair"),
    ("1016", "Algorithms Unlocked", "Ravi Kumar"),
    ("1017", "Clean Code", "Maya Menon"),
    ("1018", "The Pragmatic Programmer", "Dev Kapoor"),
    ("1019", "Database Basics", "Ardhra Gireesh"),
    ("1020", "Learning SQL", "Priya Python"),
]


def seed_library(book_repo):
    """Put every book above into the library, with 1 copy each."""
    copy_id = 1
    for isbn, title, author in BOOKS:
        book = Book(isbn, title, author)
        book_repo.add_book(book)
        book_repo.add_copy(Copy(copy_id, book))
        copy_id += 1