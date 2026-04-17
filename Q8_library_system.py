'''
Program: Library Management System
Description: This program implements a basic library management system using OOP.
It defines a Book class (with encapsulation via private attributes) and a Library
class that manages a collection of books stored in a CSV file.
Features: Add a book, borrow a book, return a book, search for a book, and
display all books. Exception handling is used for all file operations.
'''

import csv
import os


class Book:
    '''
    Represents a library book with encapsulation.
    Private attributes are accessed via getter and setter methods.
    '''

    def __init__(self, book_id, title, author, is_available=True):
        '''Initialize book with private attributes to enforce encapsulation.'''
        self.__book_id = book_id        # Private attribute
        self.__title = title            # Private attribute
        self.__author = author          # Private attribute
        self.__is_available = is_available  # Private attribute

    # --- Getters ---
    def get_book_id(self):
        return self.__book_id

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author

    def is_available(self):
        return self.__is_available

    # --- Setters ---
    def set_available(self, status):
        '''Update availability status (True = available, False = borrowed).'''
        self.__is_available = status

    def __str__(self):
        '''Return a readable string representation of the book.'''
        status = "Available" if self.__is_available else "Borrowed"
        return f"{self.__book_id}: '{self.__title}' by {self.__author} [{status}]"


class Library:
    '''
    Manages a collection of Book objects with CSV file persistence.
    Supports adding, borrowing, returning, searching, and displaying books.
    '''

    def __init__(self, filename='library_books.csv'):
        '''Initialize the library and load existing books from the CSV file.'''
        self.filename = filename
        self.books = []
        self.load_books()

    def load_books(self):
        '''Load all book records from the CSV file into memory.'''
        if not os.path.exists(self.filename):
            return  # No file yet; start with empty library

        try:
            with open(self.filename, 'r') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    # Reconstruct Book objects from CSV data
                    b = Book(row['book_id'], row['title'], row['author'],
                             row['is_available'] == 'True')
                    self.books.append(b)
        except Exception as e:
            print(f"Error loading books: {e}")

    def save_books(self):
        '''Save all current books back to the CSV file.'''
        try:
            with open(self.filename, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(['book_id', 'title', 'author', 'is_available'])  # Header

                # Write each book using its getter methods (encapsulation)
                for b in self.books:
                    writer.writerow([b.get_book_id(), b.get_title(),
                                     b.get_author(), b.is_available()])
        except Exception as e:
            print(f"Error saving books: {e}")

    def add_book(self, book):
        '''Add a new Book to the library and save.'''
        self.books.append(book)
        self.save_books()
        print(f"Book '{book.get_title()}' added to the library!")

    def search_book(self, title):
        '''Search for a book by title (case-insensitive). Returns Book or None.'''
        for b in self.books:
            if b.get_title().lower() == title.lower():
                return b
        return None

    def borrow_book(self, title):
        '''Mark a book as borrowed if it is available.'''
        book = self.search_book(title)
        if book and book.is_available():
            book.set_available(False)  # Use setter to modify private attribute
            self.save_books()
            print(f"You have borrowed '{book.get_title()}'. Enjoy reading!")
        elif book and not book.is_available():
            print(f"Sorry, '{title}' is currently borrowed by someone else.")
        else:
            print(f"Book '{title}' not found in the library.")

    def return_book(self, title):
        '''Mark a borrowed book as returned/available.'''
        book = self.search_book(title)
        if book and not book.is_available():
            book.set_available(True)  # Use setter to update private attribute
            self.save_books()
            print(f"'{book.get_title()}' has been returned successfully.")
        elif book and book.is_available():
            print(f"'{title}' was not recorded as borrowed.")
        else:
            print(f"Book '{title}' not found in the library.")

    def display_books(self):
        '''Display all books in the library.'''
        if not self.books:
            print("The library has no books yet.")
            return
        print("\n=== Library Books ===")
        for b in self.books:
            print(b)  # Uses Book.__str__


# --- Main Program ---

lib = Library()

while True:
    # Display menu options
    print("\n--- Library Menu ---")
    print("1. Add Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. Display All Books")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == '1':
        # Collect book details from user
        b = Book(input("Book ID: "), input("Title: "), input("Author: "))
        lib.add_book(b)

    elif choice == '2':
        lib.borrow_book(input("Enter book title to borrow: "))

    elif choice == '3':
        lib.return_book(input("Enter book title to return: "))

    elif choice == '4':
        title = input("Enter book title to search: ")
        b = lib.search_book(title)
        if b:
            print(f"Found: {b}")
        else:
            print(f"Book '{title}' not found!")

    elif choice == '5':
        lib.display_books()

    elif choice == '6':
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number from 1 to 6.")
