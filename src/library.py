class Library:
    def __init__(self):
        # Dictionary to store books
        # key   -> book_id
        # value -> book details
        self.books = {}

    def add_book(self, book_id, title, author):
        # Check for duplicate Book ID
        if book_id in self.books:
            raise ValueError("Book ID already exists")

        # Add book with default status = Available
        self.books[book_id] = {
            "title": title,
            "author": author,
            "status": "Available"
        }
