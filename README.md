# Library Book Catalog & Circulation CLI

A command-line program to manage a library's book catalog, track borrowing
and returns, and save all data permanently in a JSON file.

## Features

- Add, view, search and remove books
- Borrow and return books (available copies update automatically)
- Member borrowing records
- Input validation: valid ISBN (checksum), non-empty title, positive copies
- Case-insensitive partial search on title and author
- Data persists across restarts (JSON file)
- Blocks borrowing when no copies are available

## Requirements

- Python 3.8 or newer (no external libraries needed)

## Project Structure

```
library_cli/
├── main.py          # CLI menu (user interaction only)
├── library.py       # Business logic (rules and operations)
├── storage.py       # Load/save JSON data
├── models.py        # Book and Member dataclasses
├── validators.py    # ISBN, title and copies validation
├── data/
│   ├── catalog.json          # Live catalog (9 sample books)
│   └── catalog_initial.json  # Clean copy of the sample data
├── screenshots/
└── README.md
```

## How to Run

```bash
cd library_cli
python main.py
```

## Menu Guide

| Option | Action | What you enter |
|---|---|---|
| 1 | Add book | ISBN, title, author, copies |
| 2 | View all books | - |
| 3 | Search books | Part of title or author |
| 4 | Remove book | ISBN |
| 5 | Borrow book | Member ID, name (new members), ISBN |
| 6 | Return book | Member ID, ISBN |
| 7 | View member's borrowed books | Member ID |
| 0 | Exit | - |

## Business Rules

- ISBN must be a valid 10 or 13 digit ISBN (dashes allowed)
- Title and author cannot be empty
- Copies must be a positive whole number
- A book with the same ISBN cannot be added twice
- A book cannot be borrowed when available copies = 0
- A member cannot borrow the same book twice
- A book cannot be removed while any copy is borrowed
- Return works only if the member actually borrowed that book

## Sample Data

`data/catalog.json` comes with 9 books. "The Mythical Man-Month" has only
1 copy, which makes it easy to test the zero-copies rule.
To reset the data: `copy data\catalog_initial.json data\catalog.json`

## Screenshots

### Main Menu
![Menu](screenshots/01_menu.png)

### View All Books
![View](screenshots/02_view_books.png)

### Search (case-insensitive, partial)
![Search](screenshots/03_search.png)

### Add Book
![Add](/library_cli/screenshots/04_add_book.png)

### Validation Error
![Validation](/library_cli/screenshots/05_validation_error.png)

### Borrow Book
![Borrow](/library_cli/screenshots/06_borrow.png)

### No Copies Available
![Zero copies](/library_cli/screenshots/07_zero_copies.png)

### Data Persists After Restart
![Persistence](/library_cli/screenshots/08_persistence.png)

### Return Book
![Return](/library_cli/screenshots/09_return.png)

## Author

Gyanendra Pandey