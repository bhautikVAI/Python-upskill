# Topic 15 - Classes and objects
# A small library system: Book, Member and Library


class Book:
    total_books = 0     # class attribute: shared by ALL books

    def __init__(self, title, author, isbn):
        # instance attributes: every book has its own
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True
        Book.total_books += 1

    @classmethod
    def from_text(cls, text):
        # gets the class (cls) instead of an object (self).
        # Mostly used as "another way to create an object", here from text like "Title; Author; ISBN"
        title, author, isbn = text.split(";")
        return cls(title.strip(), author.strip(), isbn.strip())

    @staticmethod
    def is_valid_isbn(isbn):
        # doesn't need self or cls, it's just a helper that belongs to Book
        digits = isbn.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

    def info(self):
        status = "available" if self.is_available else "borrowed"
        return f"{self.title} by {self.author} ({status})"


class Member:
    MAX_BOOKS = 2

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed = []

    @property
    def book_count(self):
        # used like a variable: member.book_count (no brackets)
        return len(self.borrowed)

    @property
    def can_borrow(self):
        return self.book_count < Member.MAX_BOOKS


class Library:
    def __init__(self, name):
        self.name = name
        self.books = {}      # isbn -> Book
        self.members = {}    # member_id -> Member

    def add_book(self, book):
        self.books[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def borrow_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.books.get(isbn)

        if member is None or book is None:
            print("Member or book not found")
        elif not book.is_available:
            print(f"Sorry {member.name}, '{book.title}' is already borrowed")
        elif not member.can_borrow:
            print(f"{member.name} already has {Member.MAX_BOOKS} books, return one first")
        else:
            book.is_available = False
            member.borrowed.append(book)
            print(f"{member.name} borrowed '{book.title}'")

    def return_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.books.get(isbn)

        if member is None or book is None or book not in member.borrowed:
            print("This member didn't borrow that book")
            return

        member.borrowed.remove(book)
        book.is_available = True
        print(f"{member.name} returned '{book.title}'")

    def show_books(self):
        print(f"--- Books in {self.name} ---")
        for book in self.books.values():
            print(" ", book.info())


# ---------- using the classes ----------

library = Library("City Library")

library.add_book(Book("Atomic Habits", "James Clear", "9780735211292"))
library.add_book(Book("The Alchemist", "Paulo Coelho", "9780062315007"))
library.add_book(Book("Rich Dad Poor Dad", "Robert Kiyosaki", "9781612680194"))
library.add_book(Book.from_text("Wings of Fire; A. P. J. Abdul Kalam; 9788173711466"))

print("Total books created:", Book.total_books)
print("Valid ISBN 978-0735211292?", Book.is_valid_isbn("978-0735211292"))
print("Valid ISBN 12345?", Book.is_valid_isbn("12345"))
print()

riya = Member("Riya", 1)
amit = Member("Amit", 2)
library.add_member(riya)
library.add_member(amit)

library.borrow_book(1, "9780735211292")
library.borrow_book(2, "9780735211292")   # already borrowed by Riya
library.borrow_book(1, "9780062315007")
library.borrow_book(1, "9788173711466")   # Riya already has 2 books
library.return_book(2, "9780062315007")   # Amit never borrowed it
library.return_book(1, "9780735211292")
library.borrow_book(2, "9780735211292")   # now Amit can take it
print()

print(riya.name, "has", riya.book_count, "book(s)")
print(amit.name, "has", amit.book_count, "book(s)")
print()

library.show_books()

# What is self? It is the object the method is called on.
# These two lines do exactly the same thing, Python passes the book in as self:
print()
book = library.books["9788173711466"]
print(book.info())
print(Book.info(book))
