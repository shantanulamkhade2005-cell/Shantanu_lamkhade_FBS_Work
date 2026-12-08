class Book:
    def __init__(self, bid, name, price, author):
        self.bid = bid
        self.name = name
        self.price = price
        self.author = author

    def __str__(self):
        return f"ID: {self.bid} | Name: {self.name} | Author: {self.author} | Price: ₹{self.price:.2f}"


class BookManager:
    def __init__(self):
        self.books = {}

    def add_book(self, book):
        if book.bid in self.books:
            print(f"\nError: Book with ID '{book.bid}' already exists.")
        else:
            self.books[book.bid] = book
            print("\nBook added successfully!")

    def delete_book(self, bid):
        if bid in self.books:
            del self.books[bid]
            print(f"\nBook with ID '{bid}' deleted successfully.")
        else:
            print(f"\nBook with ID '{bid}' not found.")

    def display_all(self):
        if not self.books:
            print("\nNo books available in the record.")
        else:
            print("\n--- All Books ---")
            for book in self.books.values():
                print(book)

    def search_book(self, bid):
        if bid in self.books:
            print("\nBook Found:")
            print(self.books[bid])
        else:
            print(f"\nBook with ID '{bid}' not found.")
