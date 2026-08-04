from book import Book
from file_handler import load_books, save_books


class Library:
    def __init__(self):
        # Load all saved books when the library starts.
        self.books = load_books(Book)

    def add_book(self):
        """Add a new book to the library."""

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

        # Create a new Book object.
        new_book = Book(book_id, title, author, year)

        # Add the book to the library.
        self.books.append(new_book)

        # Save the updated list to the JSON file.
        save_books(self.books)

        print("\nBook added successfully!")

    def view_books(self):
        """Display all books."""

        print("\n Library Books ")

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

    def search_book(self):
        """Search books by title."""

        print("\n===== Search Book =====")

        keyword = input("Enter book title: ").strip().lower()

        found = False

        # Search every book for the entered keyword.
        for book in self.books:
            if keyword in book.title.lower():

                status = "Available" if book.available else "Borrowed"

                print("-" * 40)
                print(f"Book ID : {book.book_id}")
                print(f"Title   : {book.title}")
                print(f"Author  : {book.author}")
                print(f"Year    : {book.year}")
                print(f"Status  : {status}")

                found = True

        if not found:
            print("\nBook not found.")