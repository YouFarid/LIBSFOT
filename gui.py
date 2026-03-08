"""
CIS189 Module 15 LIBSOFT Mangment Software (Final Project).

Program: gui.py
Author: Youssef Farid
Last date modified: 7/28/2024

The GUI File for LIBSOFT.

Due to the complexty of such a project and the various things
that have went wrong  with databases and Querys and functions calls
I took the liberty to use stack overflow and the help of one of my friends
(He was pretty useless tbf, but academic honesty So i'm mentioning this)

But Yeah I used Stackover Flow and googling several times throughout in general, just saying.
"""
import tkinter as tk
from tkinter import messagebox
from library import Library, Book, Member, LibraryException

class LibraryGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("LIBSOFT")

        self.library = Library("library.db")
        self.library.create_tables()

        self.create_widgets()

    def create_widgets(self):
        # Create database button
        tk.Button(self.root, text="Create Database & Table", command=self.library.create_tables).grid(row=0, column=0, padx=10, pady=10)

        # Add Member button
        tk.Label(self.root, text="Member First Name:").grid(row=1, column=0, padx=10, pady=5)
        self.member_first_name = tk.Entry(self.root)
        self.member_first_name.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Member Last Name:").grid(row=2, column=0, padx=10, pady=5)
        self.member_last_name = tk.Entry(self.root)
        self.member_last_name.grid(row=2, column=1, padx=10, pady=5)

        tk.Button(self.root, text="Add Member", command=self.add_member).grid(row=3, column=0, columnspan=2, padx=10, pady=10)

        # Add Book button
        tk.Label(self.root, text="Book Title:").grid(row=4, column=0, padx=10, pady=5)
        self.book_title = tk.Entry(self.root)
        self.book_title.grid(row=4, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Book Author:").grid(row=5, column=0, padx=10, pady=5)
        self.book_author = tk.Entry(self.root)
        self.book_author.grid(row=5, column=1, padx=10, pady=5)

        tk.Button(self.root, text="Add Book", command=self.add_book).grid(row=6, column=0, columnspan=2, padx=10, pady=10)

        # Borrow book button
        tk.Label(self.root, text="Borrower Name:").grid(row=7, column=0, padx=10, pady=5)
        self.borrower_name = tk.Entry(self.root)
        self.borrower_name.grid(row=7, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Book Title:").grid(row=8, column=0, padx=10, pady=5)
        self.borrow_book_title = tk.Entry(self.root)
        self.borrow_book_title.grid(row=8, column=1, padx=10, pady=5)

        tk.Button(self.root, text="Borrow Book", command=self.borrow_book).grid(row=9, column=0, columnspan=2, padx=10, pady=10)

        # Return book button
        tk.Label(self.root, text="Returner Name:").grid(row=10, column=0, padx=10, pady=5)
        self.returner_name = tk.Entry(self.root)
        self.returner_name.grid(row=10, column=1, padx=10, pady=5)

        tk.Label(self.root, text="Book Title:").grid(row=11, column=0, padx=10, pady=5)
        self.return_book_title = tk.Entry(self.root)
        self.return_book_title.grid(row=11, column=1, padx=10, pady=5)

        tk.Button(self.root, text="Return Book", command=self.return_book).grid(row=12, column=0, columnspan=2, padx=10, pady=10)

        # View members buttons
        tk.Button(self.root, text="View Members", command=self.view_members).grid(row=13, column=0, columnspan=2, padx=10, pady=10)

        # View books buttons
        tk.Button(self.root, text="View Books", command=self.view_books).grid(row=14, column=0, columnspan=2, padx=10, pady=10)

        # Exit button buttons
        tk.Button(self.root, text="Exit", command=self.root.quit).grid(row=15, column=0, columnspan=2, padx=10, pady=10)

    # Buttons Main function calls. 

    def add_member(self):
        try:
            first_name = self.member_first_name.get()
            last_name = self.member_last_name.get()
            if first_name and last_name:
                member = Member(f"{first_name} {last_name}")
                self.library.add_member(member)
                self.member_first_name.delete(0, tk.END)
                self.member_last_name.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Please enter both first name and last name.")
        except LibraryException as e:
            messagebox.showerror("Error", str(e))

    def add_book(self):
        try:
            title = self.book_title.get()
            author = self.book_author.get()
            if title and author:
                book = Book(title, author)
                self.library.add_book(book)
                self.book_title.delete(0, tk.END)
                self.book_author.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Please enter both title and author.")
        except LibraryException as e:
            messagebox.showerror("Error", str(e))

    def borrow_book(self):
        try:
            member_name = self.borrower_name.get()
            book_title = self.borrow_book_title.get()
            if member_name and book_title:
                self.library.borrow_book(member_name, book_title)
                self.borrower_name.delete(0, tk.END)
                self.borrow_book_title.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Please enter both member name and book title.")
        except LibraryException as e:
            messagebox.showerror("Error", str(e))

    def return_book(self):
        try:
            member_name = self.returner_name.get()
            book_title = self.return_book_title.get()
            if member_name and book_title:
                self.library.return_book(member_name, book_title)
                self.returner_name.delete(0, tk.END)
                self.return_book_title.delete(0, tk.END)
            else:
                messagebox.showerror("Error", "Please enter both member name and book title.")
        except LibraryException as e:
            messagebox.showerror("Error", str(e))

    def view_members(self):
        try:
            members = self.library.select_all_members()
            member_list = "\n".join([str(member) for member in members])
            messagebox.showinfo("Members", member_list)
        except LibraryException as e:
            messagebox.showerror("Error", str(e))

    def view_books(self):
        try:
            books = self.library.select_all_books()
            book_list = "\n".join([str(book) for book in books])
            messagebox.showinfo("Books", book_list)
        except LibraryException as e:
            messagebox.showerror("Error", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryGUI(root)
    root.mainloop()
