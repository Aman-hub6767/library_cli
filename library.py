from models import Book, Member
from storage import load_data, save_data, DATA_FILE
from validators import (
    clean_isbn, is_valid_isbn, is_valid_title, is_valid_copies
)


class Library:
    def __init__(self, path=DATA_FILE):
        self.path = path
        self.books, self.members = load_data(self.path)

    def _save(self):
        save_data(self.books, self.members, self.path)

    # ---------- ADD ----------
    def add_book(self, isbn, title, author, copies):
        isbn = clean_isbn(isbn)

        if not is_valid_isbn(isbn):
            raise ValueError("Invalid ISBN. Use a valid 10 or 13 digit ISBN.")
        if not is_valid_title(title):
            raise ValueError("Title cannot be empty.")
        if not author or not author.strip():
            raise ValueError("Author cannot be empty.")
        if not is_valid_copies(copies):
            raise ValueError("Copies must be a positive whole number.")
        if isbn in self.books:
            raise ValueError("A book with this ISBN already exists.")

        book = Book(isbn, title.strip(), author.strip(), copies, copies)
        self.books[isbn] = book
        self._save()
        return book

    # ---------- VIEW ----------
    def get_all_books(self):
        return sorted(self.books.values(), key=lambda b: b.title.lower())

    # ---------- SEARCH ----------
    def search_books(self, query):
        query = query.strip().lower()
        if not query:
            return []
        return [
            b for b in self.get_all_books()
            if query in b.title.lower() or query in b.author.lower()
        ]

    # ---------- REMOVE ----------
    def remove_book(self, isbn):
        isbn = clean_isbn(isbn)

        if isbn not in self.books:
            raise ValueError("Book not found.")

        book = self.books[isbn]
        if book.available_copies < book.total_copies:
            raise ValueError("Cannot remove: some copies are currently borrowed.")

        removed = self.books.pop(isbn)
        self._save()
        return removed

        # ---------- BORROW ----------
    def borrow_book(self, member_id, isbn, member_name=""):
        member_id = member_id.strip()
        isbn = clean_isbn(isbn)

        if not member_id:
            raise ValueError("Member ID cannot be empty.")
        if isbn not in self.books:
            raise ValueError("Book not found.")

        book = self.books[isbn]

        # new member? create the record
        member = self.members.get(member_id)
        if member is None:
            member = Member(member_id, member_name.strip() or member_id, [])

        if isbn in member.borrowed_isbns:
            raise ValueError("You have already borrowed this book.")
        if book.available_copies <= 0:
            raise ValueError("No copies available right now.")

        book.available_copies -= 1
        member.borrowed_isbns.append(isbn)
        self.members[member_id] = member
        self._save()
        return book

    # ---------- RETURN ----------
    def return_book(self, member_id, isbn):
        member_id = member_id.strip()
        isbn = clean_isbn(isbn)

        if isbn not in self.books:
            raise ValueError("Book not found.")

        member = self.members.get(member_id)
        if member is None or isbn not in member.borrowed_isbns:
            raise ValueError("This member has not borrowed this book.")

        book = self.books[isbn]
        book.available_copies += 1
        member.borrowed_isbns.remove(isbn)
        self._save()
        return book

    # ---------- MEMBER RECORD ----------
    def get_member_books(self, member_id):
        member = self.members.get(member_id.strip())
        if member is None:
            return []
        return [self.books[i] for i in member.borrowed_isbns if i in self.books]