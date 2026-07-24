from book import Book
from file_handler import load_books


class Library:
    def __init__(self):
        # Load all books from the JSON file when the library starts.
        self.books = load_books(Book)