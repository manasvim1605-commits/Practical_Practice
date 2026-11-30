import datetime

class Book:
    def __init__(self, bid, title, author):
        self.bid = bid
        self.title = title
        self.author = author
        self.__available = True

    def get_status(self):
        return self.__available

    def set_status(self, status):
        self.__available = status

    def issue(self):
        if self.__available:
            self.__available = False
            print("Book issued successfully")
        else:
            print("Book is already issued")

    def return_book(self):
        self.__available = True
        print("Book returned successfully")

    def display(self):
        print(self.bid, self.title, self.author, self.__available)


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        for b in self.books:
            b.display()


lib = Library()

try:
    n = int(input("Enter number of books: "))

    for i in range(n):
        bid = int(input("Book ID: "))
        title = input("Title: ")
        author = input("Author: ")

        b = Book(bid, title, author)
        lib.add_book(b)

    lib.display_books()

    today = datetime.date.today()
    print("Date:", today)

except ValueError as e:
    print("Error:", e)