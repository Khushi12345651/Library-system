from library import Library
from book import Book
from member import Member

# -----------------------------
#   MAIN MENU
# -----------------------------
def main():
    library = Library()

    while True:
        print("\n========== Library Menu ==========")
        print("1. Add Book")
        print("2. Add Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Show All Books")
        print("6. Show All Members")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            book_id = input("Book ID: ")
            title = input("Title: ")
            author = input("Author: ")
            library.add_book(Book(book_id, title, author))

        elif choice == "2":
            member_id = input("Member ID: ")
            name = input("Name: ")
            library.add_member(Member(member_id, name))

        elif choice == "3":
            member_id = input("Member ID: ")
            book_id = input("Book ID: ")
            library.borrow_book(member_id, book_id)

        elif choice == "4":
            member_id = input("Member ID: ")
            book_id = input("Book ID: ")
            library.return_book(member_id, book_id)

        elif choice == "5":
            library.show_books()

        elif choice == "6":
            library.show_members()

        elif choice == "7":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
