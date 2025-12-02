"""cls is a convention used in Python to refer to the class itself inside class methods.

Just like self refers to the current instance, cls refers to the class from which the method is called.

"""
class Library:
    no_of_books = 0
    books = []

    def __init__(self, book_name, book_id):
        self.book_name = book_name
        self.book_id = book_id
        Library.no_of_books += 1
        Library.books.append(book_name)

    def get_book_info(self):
        print(f"Book Name: {self.book_name}, Book ID: {self.book_id}")

    def set_book_info(self, name, id):
        self.book_name = name
        self.book_id = id
        Library.no_of_books += 1
        Library.books.append(name)

    @classmethod
    def show_all_books(cls):
        print("Books in Library:")
        for book in cls.books:
            print(f"- {book}")

    @classmethod
    def total_books(cls):
        print(f"Total number of books: {cls.no_of_books}")


# Example usage:
library1 = Library("Harry Potter", 200)
library1.get_book_info()
Library.total_books()
Library.show_all_books()

# Adding another book using setter method
library1.set_book_info("Sherlock Holmes", 201)
library1.get_book_info()
Library.total_books()
Library.show_all_books()
