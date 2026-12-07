import os
from library import Library

TEST_FILE = "data/test_catalog.json"
if os.path.exists(TEST_FILE):
    os.remove(TEST_FILE)

ISBN = "9780132350884"
lib = Library(TEST_FILE)
lib.add_book(ISBN, "Clean Code", "Robert C. Martin", 1)  # only 1 copy

lib.borrow_book("M001", ISBN, "Rahul")
print("Available:", lib.books[ISBN].available_copies)

# copies are zero now -> another member should be blocked
try:
    lib.borrow_book("M002", ISBN, "Priya")
except ValueError as e:
    print("Error:", e)

# same member borrowing again
try:
    lib.borrow_book("M001", ISBN)
except ValueError as e:
    print("Error:", e)

# return
lib.return_book("M001", ISBN)
print("Available after return:", lib.books[ISBN].available_copies)

# returning again
try:
    lib.return_book("M001", ISBN)
except ValueError as e:
    print("Error:", e)

# unknown book
try:
    lib.borrow_book("M001", "9780131103627")
except ValueError as e:
    print("Error:", e)

# M002 borrows now, then reload from file (persistence check)
lib.borrow_book("M002", ISBN, "Priya")
lib2 = Library(TEST_FILE)
print("After reload available:", lib2.books[ISBN].available_copies)
print([b.title for b in lib2.get_member_books("M002")])

# cannot remove a borrowed book
try:
    lib2.remove_book(ISBN)
except ValueError as e:
    print("Error:", e)

os.remove(TEST_FILE)