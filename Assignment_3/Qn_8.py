import csv

# File name to store books
filename = "library_books.csv"

# Book class representing a single book
class Book:
    def __init__(self, book_id, title, author, available=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available  # True if the book is available

    # Return dictionary representation for CSV
    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "available": self.available
        }


# Library class to manage books
class Library:
    def __init__(self):
        # Load books from file
        self.books = self.load_books()

    # Load books from CSV file
    def load_books(self):
        books = []
        try:
            with open(filename, mode='r', newline='') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    books.append(Book(row["book_id"], row["title"], row["author"], row["available"] == "True"))
        except FileNotFoundError:
            # If file does not exist, start with an empty library
            pass
        except Exception as e:
            print(f"Error loading books: {e}")
        return books

    # Save books to CSV file
    def save_books(self):
        try:
            with open(filename, mode='w', newline='') as file:
                fieldnames = ["book_id", "title", "author", "available"]
                writer = csv.DictWriter(file, fieldnames=fieldnames)
                writer.writeheader()
                for book in self.books:
                    writer.writerow(book.to_dict())
        except Exception as e:
            print(f"Error saving books: {e}")

    # Add a new book to the library
    def add_book(self, book):
        self.books.append(book)
        self.save_books()
        print(f"Book '{book.title}' added successfully.")

    # Borrow a book by ID
    def borrow_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.available:
                    book.available = False
                    self.save_books()
                    print(f"You have successfully borrowed '{book.title}'.")
                    return
                else:
                    print(f"Book '{book.title}' is currently not available.")
                    return
        print("Book ID not found!")

    # Return a book by ID
    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.available:
                    book.available = True
                    self.save_books()
                    print(f"You have successfully returned '{book.title}'.")
                    return
                else:
                    print(f"Book '{book.title}' was not borrowed.")
                    return
        print("Book ID not found!")

    # Search for a book by title or author
    def search_book(self, keyword):
        found = False
        print("\nSearch Results:")
        for book in self.books:
            if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower():
                status = "Available" if book.available else "Not Available"
                print(f"ID: {book.book_id}, Title: {book.title}, Author: {book.author}, Status: {status}")
                found = True
        if not found:
            print("No books found matching the search keyword.")


# Main program
library = Library()

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. Exit")
    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        book = Book(book_id, title, author)
        library.add_book(book)

    elif choice == "2":
        book_id = input("Enter Book ID to borrow: ")
        library.borrow_book(book_id)

    elif choice == "3":
        book_id = input("Enter Book ID to return: ")
        library.return_book(book_id)

    elif choice == "4":
        keyword = input("Enter book title or author to search: ")
        library.search_book(keyword)

    elif choice == "5":
        print("Exiting the Library Management System. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 5.")