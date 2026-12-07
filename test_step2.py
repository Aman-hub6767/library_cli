from models import Book, Member
from storage import save_data, load_data

TEST_FILE = "data/test_catalog.json"

books = {
    "9780131103627": Book("9780131103627", "The C Programming Language", "Kernighan & Ritchie", 3, 3)
}
members = {
    "M001": Member("M001", "Rahul", [])
}

save_data(books, members, TEST_FILE)
print("Saved.")

loaded_books, loaded_members = load_data(TEST_FILE)
print(loaded_books)
print(loaded_members)