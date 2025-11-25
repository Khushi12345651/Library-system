import os
import json
from book import Book
from member import Member

# -----------------------------
#   CLASS : Library
# -----------------------------

class Library:
    def __init__(self, books_file="books.json", members_file="members.json"):
        self.books_file = books_file
        self.members_file = members_file
        self.books = self.load_data(self.books_file)
        self.members = self.load_data(self.members_file)

    # ---------- File Handling ----------
    def load_data(self, file_path):
        if not os.path.exists(file_path):
            return {}
        with open(file_path, "r") as file:
            return json.load(file)

    def save_data(self, file_path, data):
        with open(file_path, "w") as file:
            json.dump(data, file, indent=4)

    # ---------- Library Operations ----------
    def add_book(self, book):
        self.books[book.book_id] = book.to_dict()
        self.save_data(self.books_file, self.books)
        print("Book added successfully!")

    def add_member(self, member):
        self.members[member.member_id] = member.to_dict()
        self.save_data(self.members_file, self.members)
        print("Member added successfully!")

    def borrow_book(self, member_id, book_id):
        if member_id not in self.members:
            print("Invalid Member ID!")
            return
        
        if book_id not in self.books:
            print("Invalid Book ID!")
            return
        
        if not self.books[book_id]["available"]:
            print("Book is already borrowed!")
            return

        # Update book & member
        self.books[book_id]["available"] = False
        self.members[member_id]["borrowed_books"].append(book_id)

        self.save_data(self.books_file, self.books)
        self.save_data(self.members_file, self.members)

        print("Book borrowed successfully!")

    def return_book(self, member_id, book_id):
        if member_id not in self.members:
            print("Invalid Member ID!")
            return
        
        if book_id not in self.members[member_id]["borrowed_books"]:
            print("This member did not borrow this book!")
            return

        self.members[member_id]["borrowed_books"].remove(book_id)
        self.books[book_id]["available"] = True

        self.save_data(self.books_file, self.books)
        self.save_data(self.members_file, self.members)

        print("Book returned successfully!")

    def show_books(self):
        print("\n--- Library Books ---")
        for book in self.books.values():
            status = "Available" if book["available"] else "Borrowed"
            print(f'{book["book_id"]} : {book["title"]} by {book["author"]} ({status})')

    def show_members(self):
        print("\n--- Library Members ---")
        for m in self.members.values():
            print(f'{m["member_id"]}: {m["name"]} | Borrowed Books: {m["borrowed_books"]}')
