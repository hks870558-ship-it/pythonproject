#=================================================
#                 PYTHON PROJECT
#=================================================

# LIBRARY MANAGEMENT SYSTEM

import os
import json

#============        DATA STORAGE     ============
books = []
issued_books = []

# ================ SAVE DATA =====================
def save_data():
    data = {
        "books": books,
        "issued_books": issued_books
    }

    try:
        with open("library_data.json", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print("Data saved successfully!")
        return True

    except OSError:
        print("Error: Unable to save data!")
        return False


#============== LOAD DATA ========================

def load_data():
    global books, issued_books
    if os.path.exists("library_data.json"):
        try:
            with open("library_data.json", "r", encoding="utf-8") as file :
                data = json.load(file)

            books = data["books"]
            issued_books = data["issued_books"]

            print("Data loaded successfully!")
        except (json.JSONDecodeError, KeyError,TypeError):
            print("Eror: Invalid Libraty Data!")
            books = []
            issued_books = []
        except OSError:
            print("Error: Unable to read data file!")

#============= ADD BOOK ========================

def add_book():
    print("\n--- ADD NEW BOOK -----")

    book_id = input("Enter Book ID: ").strip()

    if not book_id:
        print("Book ID cannot be empty!")
        return
    for book in books:
        if book["id"] == book_id:
            print("Book ID already exists!")
            return

    name = input("Enter Book Name: ")
    author = input("Enter Author Name: ")

    if not name or not author:
        print("Book name and author cannot be empty!")
        return

    try:
        quantity = int(input("Enter Quantity: "))
        if quantity <= 0:
            print("Quantity must be positive!")
            return

    except ValueError:
        print("Please enter a valid quantity!")
        return

    book = {
        "id" : book_id,
        "name" : name,
        "author" : author,
        "quantity" : quantity
    }
    books.append(book)
    save_data()

    print("Book Added Successfully!")

#================== VIEW BOOKS ================
def view_books():

    print("\n--- ALL BOOKS ---")

    if not books:
        print("No books Available!")

        return
    for book in books:
        print("============================")
        print("Book ID :",book["id"])
        print("Book Name :",book["name"])
        print("Author:", book["author"])
        print("Available Quantiy:", book["quantity"])

#============ SEARCH BOOK ========================

def search_book():
    print("\n--- SEARCH BOOK ---")

    keyword = input("Enter Book ID or Name: ").lower()

    found = False

    for book in books:
        if (keyword ==  book["id"].lower() or keyword in book["name"].lower()):
            print("\nBook Found!")
            print("ID:", book["id"])
            print("Name:", book["name"])
            print("Author:", book["author"])
            print("Quantity:", book["quantity"])

            found = True
    if not found:
        print("Book not found!")

#=============== ISSUE BOOK ======================

def issue_book():
    print("\n--- ISSUE BOOK ---")

    book_id = input("Enter Book ID: ").strip()
    student_name = input("Enter Student Name: ").strip()
    student_id = input("Enter Student ID: ").strip()

    if not book_id or not student_name or not student_id:
        print("All fields are required!")
        return

    for book in books:

        if book["id"] == book_id:

            if book["quantity"] <= 0:
                print("Book is currently unavailable!")
                return

            for record in issued_books:
                if (record["student_id"] == student_id
                    and record["book_id"] == book_id):

                    print("This student already has this book!")
                    return

            book["quantity"] -= 1

            record = {
                "book_id": book_id,
                "book_name": book["name"],
                "student_name": student_name,
                "student_id": student_id
            }

            issued_books.append(record)
            save_data()

            print("Book issued successfully!")
            return

    print("Book ID not found!")


#============ RETURN BOOK =================

def  return_book():
    print("\n --- RETURN BOOK ---")

    student_id = input("Enter Student ID: ").strip()
    book_id = input("Enter Book ID: ").strip()

    if not student_id or not book_id:
        print("Student ID and Book ID are required!")
        return

    for record in issued_books:
        if record["student_id"] == student_id and record["book_id"] == book_id:
            for book in books:
                if book["id"] == book_id:
                    book["quantity"] += 1
                    issued_books.remove(record)
                    save_data()

                    print("Book returned successfully!")

                    return
            print("Error: Original book record not found!")
            return

    print("No matching issued record found!")

#================= ISSUED BOOKS =============
def view_issued_books():
    print("\n--- ISSUED BOOK ---")

    if not issued_books:
        print("No books are currently issued!")

        return
    for record in issued_books:
        print("========================")
        print("Book:", record["book_name"])
        print("Student:", record["student_name"])
        print("Student ID:",record["student_id"])
        print("Book ID:", record["book_id"])

#=================== DELETE BOOK =================

def delete_book():

    print("\n--- DELETE BOOK ---")

    book_id = input("Enter Book ID to delete:")

    if not book_id:
        print("Book ID cannot be empty!")
        return
    for book in books:
        if book["id"] == book_id:
            for record in issued_books:
                if record["book_id"] == book_id:
                    print("Cannot delete this book!")
                    print("This book is currently issued.")
                    return

                confirm = input("Are you want to delete this book? (yes/no):").strip().lower()

                if confirm == "yes":
                    books.remove(book)

                    if save_data():
                        print("Book deleted successfully!")
                    else:
                        print("Warning! Book deleted in memory, but saving failed!")
                    return
                else:
                    print("Book deletion cancelled!")
                    return
    print("Book ID not found")             



#=============== MAIN MENU =======================

def main():
    load_data()

    while True:

        print("\n=========================================")
        print("      LIBRARY MANAGEMENT SYSTEM            ")
        print("===========================================")

        print("1. Add Book")
        print("2. View All Book")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. View Issued Book")
        print("7. Delete Book")
        print("8. Exit")

        print("===========================================")

        choice = input("Enter your choice(1-7):")

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            view_issued_books()
        elif choice == "7":
            delete_book()
        elif choice == "8":
            save_data()
            print("Thank you for using library management system!")
            break
        else:
            print("Invalid Choice! Try Again")

#==================== PROGRAM START ==============

if __name__ == "__main__":
    main()

