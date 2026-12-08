import books

def main():
    manager = books.BookManager()

    while True:
        print("\n=== Book Management Menu ===")
        print("1. Add Book")
        print("2. Delete book by id")
        print("3. Display all books")
        print("4. Search book by id")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == '1':
            bid = input("Enter Book ID: ")
            name = input("Enter Book Name: ")
            try:
                price = float(input("Enter Book Price: "))
            except ValueError:
                print("Invalid price! Please enter a numeric value.")
                continue
            author = input("Enter Author Name: ")

            new_book = books.Book(bid, name, price, author)
            manager.add_book(new_book)

        elif choice == '2':
            bid = input("Enter Book ID to delete: ")
            manager.delete_book(bid)

        elif choice == '3':
            manager.display_all()

        elif choice == '4':
            bid = input("Enter Book ID to search: ")
            manager.search_book(bid)

        elif choice == '5':
            print("Exiting program. Goodbye!")
            break

        else:
            print("Invalid choice! Please select 1, 2, 3, 4, or 5.")

if __name__ == "__main__":
    main()
