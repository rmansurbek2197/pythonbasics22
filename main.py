class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.borrowed_books = []

    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def return_book(self, book):
        self.borrowed_books.remove(book)


class Book:
    def __init__(self, title, author, publication_date):
        self.title = title
        self.author = author
        self.publication_date = publication_date
        self.borrowed = False
        self.due_date = None

    def borrow(self, due_date):
        self.borrowed = True
        self.due_date = due_date

    def return_book(self):
        self.borrowed = False
        self.due_date = None


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.users = []

    def add_book(self, book):
        self.books.append(book)

    def add_user(self, user):
        self.users.append(user)

    def calculate_fine(self, user, book, return_date):
        if book.due_date is None:
            return 0
        due_date = book.due_date
        fine = 0
        if return_date > due_date:
            fine = (return_date - due_date).days * 0.1
        return fine


class OverduePenalty:
    def __init__(self, fine_per_day):
        self.fine_per_day = fine_per_day

    def calculate_penalty(self, overdue_days):
        return overdue_days * self.fine_per_day


user1 = User("John Doe", "johndoe@example.com")
book1 = Book("Python Programming", "John Smith", "2020-01-01")
library = Library("Public Library")
library.add_book(book1)
library.add_user(user1)

book1.borrow("2024-04-20")
user1.borrow_book(book1)

return_date = "2024-04-25"
fine = library.calculate_fine(user1, book1, return_date)
overdue_penalty = OverduePenalty(0.1)
overdue_days = (return_date - book1.due_date).days
penalty = overdue_penalty.calculate_penalty(overdue_days)

print("Fine:", fine)
print("Overdue Penalty:", penalty)