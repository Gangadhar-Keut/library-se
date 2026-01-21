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
    def borrow_book(self, book_id):
        if book_id not in self.books:
            raise ValueError("Book does not exist")

        if self.books[book_id]["status"] == "Borrowed":
            raise ValueError("Book already borrowed")

        self.books[book_id]["status"] = "Borrowed"

    def return_book(self, book_id):
        if book_id not in self.books:
            raise ValueError("Book does not exist")

        self.books[book_id]["status"] = "Available"
        
    def generate_report(self):
        report_lines = []
        report_lines.append("Book ID | Title | Author | Status")

        for book_id, details in self.books.items():
            line = f"{book_id} | {details['title']} | {details['author']} | {details['status']}"
            report_lines.append(line)

        return "\n".join(report_lines)

