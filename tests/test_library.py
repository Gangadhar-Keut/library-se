import unittest
from src.library import Library

class TestLibrarySprint1(unittest.TestCase):

    def setUp(self):
        # Runs before every test
        self.library = Library()

    def test_add_book_success(self):
        self.library.add_book("B1", "Artificial Intelligence", "Russell")

        self.assertIn("B1", self.library.books)
        self.assertEqual(self.library.books["B1"]["title"], "Artificial Intelligence")
        self.assertEqual(self.library.books["B1"]["author"], "Russell")
        self.assertEqual(self.library.books["B1"]["status"], "Available")

    def test_add_duplicate_book_raises_error(self):
        self.library.add_book("B1", "AI", "Russell")

        with self.assertRaises(ValueError):
            self.library.add_book("B1", "ML", "Tom Mitchell")


if __name__ == "__main__":
    unittest.main()
class TestLibrarySprint2(unittest.TestCase):

    def setUp(self):
        self.library = Library()
        self.library.add_book("B1", "AI", "Russell")

    def test_borrow_available_book(self):
        self.library.borrow_book("B1")
        self.assertEqual(self.library.books["B1"]["status"], "Borrowed")

    def test_borrow_unavailable_book_raises_error(self):
        self.library.borrow_book("B1")

        with self.assertRaises(ValueError):
            self.library.borrow_book("B1")

    def test_return_book_updates_status(self):
        self.library.borrow_book("B1")
        self.library.return_book("B1")

        self.assertEqual(self.library.books["B1"]["status"], "Available")
class TestLibrarySprint3(unittest.TestCase):

    def setUp(self):
        self.library = Library()
        self.library.add_book("B1", "AI", "Russell")

    def test_report_contains_header(self):
        report = self.library.generate_report()
        self.assertIn("Book ID | Title | Author | Status", report)

    def test_report_contains_book_entry(self):
        report = self.library.generate_report()
        self.assertIn("B1 | AI | Russell | Available", report)
