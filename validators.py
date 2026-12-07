def clean_isbn(isbn: str) -> str:
    """Remove dashes and spaces: '978-0-13-110362-7' -> '9780131103627'"""
    return isbn.replace("-", "").replace(" ", "").strip()


def is_valid_isbn(isbn: str) -> bool:
    isbn = clean_isbn(isbn)
    if len(isbn) == 10:
        # first 9 must be digits, last can be digit or X
        if not (isbn[:9].isdigit() and (isbn[9].isdigit() or isbn[9] in "Xx")):
            return False
        total = 0
        for i, ch in enumerate(isbn):
            value = 10 if ch in "Xx" else int(ch)
            total += value * (10 - i)
        return total % 11 == 0
    if len(isbn) == 13:
        if not isbn.isdigit():
            return False
        total = sum(int(ch) * (1 if i % 2 == 0 else 3) for i, ch in enumerate(isbn))
        return total % 10 == 0
    return False


def is_valid_title(title: str) -> bool:
    return bool(title and title.strip())


def is_valid_copies(copies) -> bool:
    return isinstance(copies, int) and copies > 0