class Book:
    def __init__(self, title):
        self.title = title
        self.borrowed = False


class Member:
    def __init__(self, name):
        self.name = name
        self.books = []

    def borrow(self, book):
        if len(self.books) >= 3:
            print("Cannot borrow more than 3 books")
        elif book.borrowed:
            print("Book is not available")
        else:
            self.books.append(book)
            book.borrowed = True
            print(book.title, "borrowed successfully")

    def return_book(self, book):
        if book in self.books:
            self.books.remove(book)
            book.borrowed = False
            print(book.title, "returned successfully")
        else:
            print("Book not found")


book1 = Book("Python")
book2 = Book("Java")
book3 = Book("C++")
book4 = Book("HTML")

member = Member("Muthu")

member.borrow(book1)
member.borrow(book2)
member.borrow(book3)
member.borrow(book4)

member.return_book(book1)