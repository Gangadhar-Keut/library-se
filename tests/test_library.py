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
