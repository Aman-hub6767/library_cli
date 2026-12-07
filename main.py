from library import Library


def print_books(books):
    if not books:
        print("\nNo books found.")
        return
    print(f"\n{'ISBN':<15}{'Title':<35}{'Author':<25}{'Avail/Total'}")
    print("-" * 85)
    for b in books:
        print(f"{b.isbn:<15}{b.title[:33]:<35}{b.author[:23]:<25}"
              f"{b.available_copies}/{b.total_copies}")


def ask_copies():
    text = input("Copies: ").strip()
    try:
        return int(text)
    except ValueError:
        return 0  # library.py will reject it with a proper message


def add_book(lib):
    print("\n--- Add Book ---")
    isbn = input("ISBN: ")
    title = input("Title: ")
    author = input("Author: ")
    copies = ask_copies()
    lib.add_book(isbn, title, author, copies)
    print("Book added successfully.")


def view_books(lib):
    print_books(lib.get_all_books())


def search_books(lib):
    query = input("\nSearch (title or author): ")
    results = lib.search_books(query)
    print_books(results)


def remove_book(lib):
    isbn = input("\nISBN of the book to remove: ")
    book = lib.remove_book(isbn)
    print(f"Removed: {book.title}")


def borrow_book(lib):
    member_id = input("\nMember ID: ")
    name = input("Member name (only needed for new members): ")
    isbn = input("ISBN to borrow: ")
    book = lib.borrow_book(member_id, isbn, name)
    print(f"Issued '{book.title}'. Copies left: {book.available_copies}")


def return_book(lib):
    member_id = input("\nMember ID: ")
    isbn = input("ISBN to return: ")
    book = lib.return_book(member_id, isbn)
    print(f"Returned '{book.title}'. Copies available: {book.available_copies}")


def member_books(lib):
    member_id = input("\nMember ID: ")
    books = lib.get_member_books(member_id)
    if not books:
        print("No borrowed books for this member.")
    else:
        print_books(books)


MENU = """
===== LIBRARY CATALOG =====
1. Add book
2. View all books
3. Search books
4. Remove book
5. Borrow book
6. Return book
7. View member's borrowed books
0. Exit
"""

ACTIONS = {
    "1": add_book,
    "2": view_books,
    "3": search_books,
    "4": remove_book,
    "5": borrow_book,
    "6": return_book,
    "7": member_books,
}


def main():
    try:
        lib = Library()
    except ValueError as e:
        print("Error:", e)
        return

    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        action = ACTIONS.get(choice)
        if action is None:
            print("Invalid choice. Please enter 0-7.")
            continue

        try:
            action(lib)
        except ValueError as e:
            print("Error:", e)

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()