from dataclasses import dataclass, field, asdict


@dataclass
class Book:
    isbn: str
    title: str
    author: str
    total_copies: int
    available_copies: int

    def to_dict(self):
        return asdict(self)

    @staticmethod
    def from_dict(data):
        return Book(**data)


@dataclass
class Member:
    member_id: str
    name: str = ""
    borrowed_isbns: list = field(default_factory=list)