class Book:
    def __init__ (self, title, author, isbn ):
        self.title = title
        self.author = author
        self.isbn = isbn

    def info(self):
        print(f"{self.title} by {self.author} (ISBN: {self.isbn})")


class Library:
    def __init__ (self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)
    
    def remove_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                self.books.remove(book)
                print(f"Removed book with ISBN: {isbn}")
                return
            print(f"No book found with ISBN: {isbn}")

    def display_books(self):
        print(f"Books in {self.name}:")
        for book in self.books:
            book.info()

b1 = Book("Atomic Habits", "James Clear", "ISBN001")
b2 = Book("The Alchemist", " Paulo Coelho", "ISBN002")

lib = Library("City Centeral Lirary")

lib.add_book(b1)
lib.add_book(b2)

lib.display_books()

lib.remove_book("ISBN001")

lib.display_books()