"""Library Management System
Concepts: conditional statements, loops, functions, operators, OOP.
"""

LOAN_DAYS = 14
FINE_PER_DAY = 2  # Rs. per late day


class Book:
    def __init__(self, book_id, title, author, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies

    def __str__(self):
        return f"[{self.book_id}] {self.title} by {self.author} - {self.copies} available"


class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed = []  # list of book ids

    def can_borrow(self):
        return len(self.borrowed) < self.MAX_BOOKS


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

    # ---- books ----
    def add_book(self, book_id, title, author, copies):
        if book_id in self.books:
            self.books[book_id].copies += copies
        else:
            self.books[book_id] = Book(book_id, title, author, copies)
        print("Book added.")

    def search(self, keyword):
        keyword = keyword.lower()
        found = [b for b in self.books.values()
                 if keyword in b.title.lower() or keyword in b.author.lower()]
        if not found:
            print("No books found.")
        for book in found:
            print(book)

    def show_books(self):
        if not self.books:
            print("Library is empty.")
        for book in self.books.values():
            print(book)

    # ---- members ----
    def add_member(self, member_id, name):
        if member_id in self.members:
            print("Member ID already exists.")
        else:
            self.members[member_id] = Member(member_id, name)
            print("Member registered.")

    # ---- issue / return ----
    def issue_book(self, member_id, book_id):
        member = self.members.get(member_id)
        book = self.books.get(book_id)
        if member is None or book is None:
            print("Invalid member or book ID.")
        elif book.copies == 0:
            print("No copies available.")
        elif not member.can_borrow():
            print(f"Limit reached ({Member.MAX_BOOKS} books).")
        elif book_id in member.borrowed:
            print("Member already has this book.")
        else:
            book.copies -= 1
            member.borrowed.append(book_id)
            print(f"Issued '{book.title}' to {member.name}. Due in {LOAN_DAYS} days.")

    def return_book(self, member_id, book_id, days_kept):
        member = self.members.get(member_id)
        if member is None or book_id not in member.borrowed:
            print("This member has not borrowed that book.")
            return
        member.borrowed.remove(book_id)
        self.books[book_id].copies += 1
        late_days = max(0, days_kept - LOAN_DAYS)
        fine = late_days * FINE_PER_DAY
        print("Book returned." + (f" Late by {late_days} days. Fine: Rs.{fine}" if fine else " No fine."))


def read_int(prompt):
    while True:  # keep asking until valid
        try:
            return int(input(prompt))
        except ValueError:
            print("Enter a number.")


def main():
    lib = Library()
    lib.add_book("B1", "Python Crash Course", "Eric Matthes", 3)
    lib.add_book("B2", "Clean Code", "Robert Martin", 2)
    lib.add_book("B3", "Wings of Fire", "A.P.J. Abdul Kalam", 1)
    lib.add_member("M1", "Ravi")

    while True:
        print("\n--- LIBRARY MENU ---")
        print("1. Add Book\n2. Show Books\n3. Search\n4. Add Member\n5. Issue Book\n6. Return Book\n7. Exit")
        choice = input("Choose option: ").strip()
        if choice == "1":
            lib.add_book(input("Book ID: "), input("Title: "), input("Author: "), read_int("Copies: "))
        elif choice == "2":
            lib.show_books()
        elif choice == "3":
            lib.search(input("Title/author keyword: "))
        elif choice == "4":
            lib.add_member(input("Member ID: "), input("Name: "))
        elif choice == "5":
            lib.issue_book(input("Member ID: "), input("Book ID: "))
        elif choice == "6":
            lib.return_book(input("Member ID: "), input("Book ID: "), read_int("Days kept: "))
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
