import json
import os

from models import Book, Member

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data", "catalog.json")


def load_data(path=DATA_FILE):
    """Returns (books, members) as two dicts.
    books   -> {isbn: Book}
    members -> {member_id: Member}
    """
    if not os.path.exists(path):
        return {}, {}  # first run, nothing saved yet

    try:
        with open(path, "r", encoding="utf-8") as f:
            raw = json.load(f)
    except json.JSONDecodeError:
        raise ValueError(f"'{path}' is corrupted (invalid JSON). Fix or delete it.")

    books = {}
    for item in raw.get("books", []):
        book = Book.from_dict(item)
        books[book.isbn] = book

    members = {}
    for item in raw.get("members", []):
        member = Member(**item)
        members[member.member_id] = member

    return books, members


def save_data(books, members, path=DATA_FILE):
    """Saves everything to the JSON file safely."""
    os.makedirs(os.path.dirname(path), exist_ok=True)

    raw = {
        "books": [b.to_dict() for b in books.values()],
        "members": [m.__dict__ for m in members.values()],
    }

    # Write to a temp file first, then replace.
    # If the program crashes while writing, the old file stays safe.
    temp_path = path + ".tmp"
    with open(temp_path, "w", encoding="utf-8") as f:
        json.dump(raw, f, indent=4)
    os.replace(temp_path, path)