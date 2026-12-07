import os
from library import Library

TEST_FILE = "data/test_catalog.json"
if os.path.exists(TEST_FILE):
    os.remove(TEST_FILE)

lib = Library(TEST_FILE)

# Add
lib.add_book("978-0-13-110362-7", "The C Programming Language", "Kernighan & Ritchie", 3)
lib.add_book("9780132350884", "Clean Code", "Robert C. Martin", 2)
print("Total books:", len(lib.get_all_books()))        # 2

# Search (case-insensitive, partial)
print([b.title for b in lib.search_books("CLEAN")])    # ['Clean Code']
print([b.title for b in lib.search_books("martin")])   # ['Clean Code']
print([b.title for b in lib.search_books("xyz")])      # []

# Validation errors
for args in [
    ("123", "Bad ISBN", "Someone", 1),
    ("9780132350884", "Duplicate", "Someone", 1),
    ("9780134685991", "   ", "Someone", 1),
    ("9780134685991", "Effective Java", "Joshua Bloch", 0),
]:
    try:
        lib.add_book(*args)
    except ValueError as e:
        print("Error:", e)

# Persistence: new Library object reads from file
lib2 = Library(TEST_FILE)
print("After reload:", len(lib2.get_all_books()))      # 2

# Remove
lib2.remove_book("9780132350884")
print("After remove:", len(lib2.get_all_books()))      # 1

os.remove(TEST_FILE)
