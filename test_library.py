"""
CIS189 Module 15 LIBSOFT Mangment Software (Final Project).

Program: test_library.py
Author: Youssef Farid
Last date modified: 7/28/2024

The testing suit for the functionality checking for the LIBSOFT.
"""
import unittest
from library import Library, Book, Member, LibraryException

class TestLibrary(unittest.TestCase):

    def setUp(self):
        """Set up test environment"""
        self.library = Library(":memory:")  # Using in-memory database for testing, no crossover with the main one
        self.library.create_tables()

    def tearDown(self):
        """Tear down test environment"""
        self.library.close_connection()

    def test_add_book(self):
        """Test adding a book"""
        book = Book("1984", "George Orwell")
        self.library.add_book(book)
        books = self.library.select_all_books()
        self.assertEqual(len(books), 1)
        self.assertEqual(books[0][1], "1984")
        self.assertEqual(books[0][2], "George Orwell")

    def test_add_member(self):
        """Test adding a member"""
        member = Member("Youssef Farid")
        self.library.add_member(member)
        members = self.library.select_all_members()
        self.assertEqual(len(members), 1)
        self.assertEqual(members[0][1], "Youssef Farid")

    def test_borrow_book(self):
        """Test returning a book that was not borrowed"""
        book = Book("1984", "George Orwell")
        member = Member("Youssef Farid")
        self.library.add_book(book)
        self.library.add_member(member)
        self.library.borrow_book("Youssef Farid", "1984")
        # Add more assertions as needed

    def test_return_book(self):
        """Test borrowing a book that Farids not exist"""
        book = Book("1984", "George Orwell")
        member = Member("Youssef Farid")
        self.library.add_book(book)
        self.library.add_member(member)
        self.library.borrow_book("Youssef Farid", "1984")
        self.library.return_book("Youssef Farid", "1984")
        # Add more assertions as needed

    def test_borrow_nonexistent_book(self):
        """Test returning a book that Farids not exist"""
        member = Member("Youssef Farid")
        self.library.add_member(member)
        with self.assertRaises(LibraryException):
            self.library.borrow_book("Youssef Farid", "Nonexistent Book")

    def test_return_nonexistent_book(self):
        """Test borrowing a book that is already borrowed"""
        member = Member("Youssef Farid")
        self.library.add_member(member)
        with self.assertRaises(LibraryException):
            self.library.return_book("Youssef Farid", "Nonexistent Book")

if __name__ == "__main__":
    unittest.main()
