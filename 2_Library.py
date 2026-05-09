class Person:
    def __init__ (self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def display_info(self):
        print(f"{self.name} - ({self.gender}) is {self.age} years old.")


class Book:
    def __init__ (self, title, author, isbn):
        self.title = title
        self.author = author
        self.available = True
        self.isbn = isbn

    def display_info(self):
        if self.available:
            print(f"The book {self.title} having author {self.author} and ISBN- {self.isbn} is available with us.")
        if not self.available:
            print(f"we do not have the book '{self.title}'. ")
        return
    

class Member(Person):
    def __init__ (self, name, age, gender, member_id, max_books_allowed):
        super(). __init__ (name, age, gender)
        self.member_id = member_id
        self.borrowed_books = []
        self.max_books_allowed = max_books_allowed

    def borrow_book(self, book):
        if not book.available:
            print("This book is not available to be borrowed.")
            return
        if len(self.borrowed_books) >= self.max_books_allowed:
            print(f"{self.name} has already borrowed the maximum allowed books.")
            return
        self.borrowed_books.append(book)
        book.available = False
        print(f"{self.name} has borrowed the book '{book.title}'.")
        
    def return_book(self, book):
        if book in self.borrowed_books:
            self.borrowed_books.remove(book)
            book.available = True
            print(f"{self.name} has returned the book '{book.title}'.")
        else:
            print("This book was not borrowed.")

    def display_info(self):
        super().display_info()
        print(f"Borrowed books by {self.name}: ")
        for b in self.borrowed_books:
            b.display_info()


class Library:
    def __init__ (self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)

    def add_member(self, member):
        self.members.append(member)

    def issue_book(self, isbn, member_id):
        for mem in self.members:
            if mem.member_id == member_id:
                for bo in self.books:
                    if bo.isbn == isbn:
                        mem.borrow_book(bo)
                        return
                print("Book not found.")
                return
        print("You are not our member, become our member first to get books from us.")
    
    def return_book(self, isbn, member_id):
        for mem in self.members:
            if mem.member_id == member_id:
                for bo in self.books:
                    if bo.isbn == isbn:
                        mem.return_book(bo)
                        return 
                print("Book not found.")
                return
        print("You were not our member to get books from us. Become our member first to get books form us.")

    def show_all_books(self):
        for bo in self.books:
            bo.display_info()
        
    def show_all_members(self):
        for mem in self.members:
            mem.display_info()

lib = Library()

b1 = Book("The Alchemist", "Paulo Coelho", "ISBN001")
b2 = Book("1984", "George Orwell", "ISBN002")

m1 = Member("Alice", 25, "Female", "M001", 1)  

lib.add_book(b1)
lib.add_book(b2)

lib.add_member(m1)

lib.issue_book("ISBN001", "M001")  
lib.issue_book("ISBN002", "M001")  

lib.return_book("ISBN001", "M001") 

lib.issue_book("ISBN002", "M001")  

lib.show_all_books()

lib.show_all_members()