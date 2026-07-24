from book import Book
from file_handler import load_books, save_books


class Library:
    def __init__(self):
        # Load all ooks 
        self.books = load_books(Book)

    def add_book(self):
        # Add a new book to the library

        print("\n Add New Book ")

        book_id = input("Enter Book ID: ").strip()
        title = input("Enter Book Title: ").strip()
        author = input("Enter Author Name: ").strip()
        year = input("Enter Published Year: ").strip()

        # Prevent duplicate Book IDs.
        for book in self.books:
            if book.book_id == book_id:
                print("\nBook ID already exists.")
                return

        # Create a Book object using the entered info.
        new_book = Book(book_id, title, author, year)

        # Store the new book in memory.
        self.books.append(new_book)

        # Save the updated book list to the JSON file.
        save_books(self.books)

        print("\nBook added successfully!")

    def view_books(self):
        #Display all books in the library.

        print("\n Library Books")

        if len(self.books) == 0:
            print("No books available.")
            return

        for book in self.books:
            status = "Available" if book.available else "Borrowed"

            print("-" * 40)
            print(f"Book ID : {book.book_id}")
            print(f"Title   : {book.title}")
            print(f"Author  : {book.author}")
            print(f"Year    : {book.year}")
            print(f"Status  : {status}")

        print("-" * 40)