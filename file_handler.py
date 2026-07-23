import json
import os

FILE_NAME = "books.json"

def save_books(books):

    data = []

    for book in books:
        data.append(book.to_dict())

    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def load_books(Book):

    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:

        data = json.load(file)

    books = []

    for item in data:
        books.append(Book.from_dict(item))

    return books