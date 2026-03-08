"""
CIS189 Module 15 LIBSOFT Mangment Software (Final Project).

Program: library.py
Author: Youssef Farid
Last date modified: 7/28/2024

The main classes and methods files for the LIBSOFT.
"""

#Import statments
import sqlite3
from sqlite3 import Error
from tkinter import messagebox

# HAHA I used PASS here, Always wanted to do so.
class LibraryException(Exception):
    """Custom exception class for the Library system"""
    pass

class Book:
    def __init__(self, title, author):
        """
        Initialize a Book.
        
        param title: Title of the book
        param author: Author of the book
        """
        self.title = title
        self.author = author

    def __str__(self):
        return f"{self.title} by {self.author}"

    def __repr__(self):
        return f"Book(title='{self.title}', author='{self.author}')"

class Member:
    def __init__(self, name):
        """
        Initialize a Member.
        
        param name: Name of the member
        """
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        """
        Borrow a book.
        
        param book: Book to be borrowed
        raises LibraryException: If the book is already borrowed
        """
        if book in self.borrowed_books:
            raise LibraryException(f"{book} is already borrowed.")
        self.borrowed_books.append(book)

    def return_book(self, book):
        """
        Return a book.
        
        param book: Book to return
        raises LibraryException: If the book is not borrowed
        """
        if book not in self.borrowed_books:
            raise LibraryException(f"{book} is not borrowed.")
        self.borrowed_books.remove(book)

    def __str__(self):
        return f"Member: {self.name}"

    def __repr__(self):
        return f"Member(name='{self.name}')"

class Library:
    
    def __init__(self, db_file):
        """
        Initialize the Library and create the sqlite database connection.
        """
        self.conn = self.create_connection(db_file)

    def create_connection(self, db_file):
        """
        Create the database connection.
        """
        try:
            conn = sqlite3.connect(db_file)
            return conn
        except Error as e:
            raise LibraryException(f"Error connecting to database: {e}")

    def close_connection(self):
        """
        Close the database connection.
        """
        if self.conn:
            self.conn.close()

    def create_tables(self):
        """
        Create tables in the SQLite database.
        
        raises LibraryException: If there is an error creating the tables
        """
        try:
            sql_create_books_table = '''CREATE TABLE IF NOT EXISTS books (
                                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                                        title TEXT NOT NULL,
                                        author TEXT NOT NULL);'''
            sql_create_members_table = '''CREATE TABLE IF NOT EXISTS members (
                                          id INTEGER PRIMARY KEY AUTOINCREMENT,
                                          name TEXT NOT NULL);'''
            sql_create_borrowed_books_table = '''CREATE TABLE IF NOT EXISTS borrowed_books (
                                                  member_id INTEGER NOT NULL,
                                                  book_id INTEGER NOT NULL,
                                                  FOREIGN KEY (member_id) REFERENCES members (id),
                                                  FOREIGN KEY (book_id) REFERENCES books (id));'''
            cur = self.conn.cursor()
            cur.execute(sql_create_books_table)
            cur.execute(sql_create_members_table)
            cur.execute(sql_create_borrowed_books_table)
            self.conn.commit()
        except Error as e:
            raise LibraryException(f"Error creating tables: {e}")

    def add_book(self, book):
        """
        Add a book to the books table.
        
        param book: Book to be added
        raises LibraryException: If there is an error adding the book
        """
        try:
            sql = '''INSERT INTO books(title, author) VALUES(?, ?)'''
            cur = self.conn.cursor()
            cur.execute(sql, (book.title, book.author))
            self.conn.commit()
            messagebox.showinfo("Success", "Book added successfully.")
        except Error as e:
            raise LibraryException(f"Error adding book: {e}")

    def add_member(self, member):
        """
        Add a member to the members table.
        
        param member: Member to be added
        raises LibraryException: If there is an error adding the member
        """
        try:
            sql = '''INSERT INTO members(name) VALUES(?)'''
            cur = self.conn.cursor()
            cur.execute(sql, (member.name,))
            self.conn.commit()
            messagebox.showinfo("Success", "Member added successfully.")
        except Error as e:
            raise LibraryException(f"Error adding member: {e}")

    def select_all_books(self):
        """
        Query all rows in the books table that are not borrowed.
        
        return: List of all available books
        raises LibraryException: If there is an error querying the books
        """
        try:
            cur = self.conn.cursor()
            cur.execute("SELECT * FROM books WHERE id NOT IN (SELECT book_id FROM borrowed_books)")
            rows = cur.fetchall()
            return rows
        except Error as e:
            raise LibraryException(f"Error querying books: {e}")

    def select_all_members(self):
        """
        Query all rows in the members table.
        
        return: List of all members
        raises LibraryException: If there is an error querying the members
        """
        try:
            cur = self.conn.cursor()
            cur.execute("SELECT * FROM members")
            rows = cur.fetchall()
            return rows
        except Error as e:
            raise LibraryException(f"Error querying members: {e}")

    def borrow_book(self, member_name, book_title):
        """
        Borrow a book for a member.
        
        param member_name: Name of the member
        param book_title: Title of the book
        raises LibraryException: If there is an error borrowing the book
        """
        try:
            cur = self.conn.cursor()
            cur.execute("SELECT id FROM members WHERE name=?", (member_name,))
            member_id = cur.fetchone()
            if not member_id:
                raise LibraryException("Member not found.")

            cur.execute("SELECT id FROM books WHERE title=?", (book_title,))
            book_id = cur.fetchone()
            if not book_id:
                raise LibraryException("Book not found.")

            cur.execute("SELECT * FROM borrowed_books WHERE book_id=?", (book_id[0],))
            if cur.fetchone():
                raise LibraryException("Book is already borrowed.")

            sql_borrow_book = '''INSERT INTO borrowed_books(member_id, book_id) VALUES(?, ?)'''
            cur.execute(sql_borrow_book, (member_id[0], book_id[0]))
            self.conn.commit()
            messagebox.showinfo("Success", "Book borrowed successfully.")
        except Error as e:
            raise LibraryException(f"Error borrowing book: {e}")

    def return_book(self, member_name, book_title):
        """
        Return a borrowed book.
        
        param member_name: Name of the member
        param book_title: Title of the book
        raises LibraryException: If there is an error returning the book
        """
        try:
            cur = self.conn.cursor()
            cur.execute("SELECT id FROM members WHERE name=?", (member_name,))
            member_id = cur.fetchone()
            if not member_id:
                raise LibraryException("Member not found.")

            cur.execute("SELECT id FROM books WHERE title=?", (book_title,))
            book_id = cur.fetchone()
            if not book_id:
                raise LibraryException("Book not found.")

            cur.execute("SELECT * FROM borrowed_books WHERE member_id=? AND book_id=?", (member_id[0], book_id[0]))
            if not cur.fetchone():
                raise LibraryException("Book was not borrowed by this member.")

            sql_return_book = '''DELETE FROM borrowed_books WHERE member_id=? AND book_id=?'''
            cur.execute(sql_return_book, (member_id[0], book_id[0]))
            self.conn.commit()
            messagebox.showinfo("Success", "Book returned successfully.")
        except Error as e:
            raise LibraryException(f"Error returning book: {e}")
