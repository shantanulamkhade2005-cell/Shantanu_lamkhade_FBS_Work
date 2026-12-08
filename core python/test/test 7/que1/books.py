class Book:
    def __init__(self, bid, name, price, author):
        self.bid = bid
        self.name = name
        self.price = price
        self.author = author

    def display(self):
        print("ID:", self.bid)
        print("Name:", self.name)
        print("Author:", self.author)
        print("Price:", self.price)


books = {}

while True:
    print("\n1. Add Book")
    print("2. Delete book by id")
    print("3. Display all books")
    print("4. Search book by id")
    print("5. Exit")

    choice = input("Enter choice (1-5): ")

    if choice == '1':
        bid = input("Enter Book ID: ")
        name = input("Enter Book Name: ")
        price = float(input("Enter Book Price: "))
        author = input("Enter Author Name: ")
        books[bid] = Book(bid, name, price, author)
        print("Book added!")

    elif choice == '2':
        bid = input("Enter Book ID to delete: ")
        if bid in books:
            del books[bid]
            print("Book deleted!")
        else:
            print("Book not found!")

    elif choice == '3':
        if not books:
            print("No books found!")
        else:
            for b in books.values():
                b.display()

    elif choice == '4':
        bid = input("Enter Book ID to search: ")
        if bid in books:
            books[bid].display()
        else:
            print("Book not found!")

    elif choice == '5':
        break
    else:
        print("Invalid choice!")
