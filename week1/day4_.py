from enum import Enum, auto


class BookStatus(Enum):
    AVAILABLE = auto()
    BORROWED = auto()
    LOST = auto()


class Book:
    def __init__(self, isbn: str, title: str, author: str):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.status = BookStatus.AVAILABLE

    def __repr__(self):
        return f"Book({self.isbn!r}, {self.title!r}, {self.status.name})"


class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id: str, name: str):
        self.member_id = member_id
        self.name = name
        self.borrowed: list[Book] = []      # a new list for each member

    def borrow(self, book: Book) -> None:
        if book.status != BookStatus.AVAILABLE:
            raise ValueError(f"'{book.title}' is not available ({book.status.name})")
        if len(self.borrowed) >= self.MAX_BOOKS:
            raise ValueError(f"{self.name} already has {self.MAX_BOOKS} books")
        book.status = BookStatus.BORROWED
        self.borrowed.append(book)

    def __repr__(self):
        return f"Member({self.member_id!r}, {self.name!r}, borrowed={self.borrowed})"