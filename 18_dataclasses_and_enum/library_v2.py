# Topic 18 - dataclasses and Enum
# Book and Member from topic 15, rewritten with @dataclass.
# The book status is now an Enum instead of True/False.

from dataclasses import dataclass, field, FrozenInstanceError
from enum import Enum


class BookStatus(Enum):
    AVAILABLE = "available"
    BORROWED = "borrowed"
    LOST = "lost"


@dataclass
class Book:
    title: str
    author: str
    isbn: str
    status: BookStatus = BookStatus.AVAILABLE    # default value


@dataclass
class Member:
    name: str
    member_id: int
    # borrowed: list = []  -> not allowed! same mutable default problem as topic 11
    borrowed: list = field(default_factory=list)  # new empty list for every member


@dataclass(frozen=True)
class LibraryCard:
    # frozen = can't be changed after it's created
    member_id: int
    valid_till: int


def borrow(member, book):
    if book.status != BookStatus.AVAILABLE:
        print(f"Can't borrow '{book.title}', it is {book.status.value}")
        return
    book.status = BookStatus.BORROWED
    member.borrowed.append(book)
    print(f"{member.name} borrowed '{book.title}'")


def give_back(member, book):
    if book in member.borrowed:
        member.borrowed.remove(book)
        book.status = BookStatus.AVAILABLE
        print(f"{member.name} returned '{book.title}'")


# ---- what @dataclass wrote for me: __init__, __repr__, __eq__ ----
book1 = Book("Atomic Habits", "James Clear", "9780735211292")
book2 = Book("The Alchemist", "Paulo Coelho", "9780062315007")
book3 = Book("Wings of Fire", "A. P. J. Abdul Kalam", "9788173711466", BookStatus.LOST)

print(book1)          # nice __repr__ for free (in topic 15 it printed <__main__.Book object at 0x...>)
print(book1 == Book("Atomic Habits", "James Clear", "9780735211292"))   # __eq__ for free
print()

riya = Member("Riya", 1)
amit = Member("Amit", 2)
print(riya)
print("Riya and Amit have different lists:", riya.borrowed is not amit.borrowed)
print()

borrow(riya, book1)
borrow(amit, book1)     # already borrowed
borrow(amit, book3)     # lost
borrow(amit, book2)
give_back(riya, book1)
borrow(amit, book1)
print()

print(f"{amit.name} has:", [b.title for b in amit.borrowed])
for book in [book1, book2, book3]:
    print(f"  {book.title:<15} -> {book.status.value}")
print()

# ---- Enum ----
print(BookStatus.BORROWED)           # BookStatus.BORROWED
print(BookStatus.BORROWED.value)     # borrowed
print(BookStatus.BORROWED.name)      # BORROWED
print(BookStatus("lost"))            # find the Enum from its value (e.g. from database)
print("All statuses:", [s.value for s in BookStatus])

# Why Enum instead of plain strings:
# book.status = "borowed"   -> typo, no error, bug later
# BookStatus.BOROWED        -> AttributeError right away
try:
    BookStatus.BOROWED
except AttributeError as e:
    print("AttributeError:", e)
print()

# ---- frozen dataclass ----
card = LibraryCard(member_id=1, valid_till=2027)
print(card)
try:
    card.valid_till = 2030
except FrozenInstanceError as e:
    print("Error:", e)
