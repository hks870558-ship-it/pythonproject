#=================================================
#                 PYTHON PROJECT
#=================================================

# LIBRARY MANAGEMENT SYSTEM

import os
import json

#============        DATA STORAGE     ============
books = []
issued_book = []

# ================ SAVE DATA =====================
def save_data():
    data = {"books" : "book" , "issued_books" : "issued_book"}
    with open("library_data.json" , "w") as file:
        json.dump(data, file, indent=4)


#============== LOAD DATA ========================

def load_data():
    global books, issued_books
    if os.path.exists("library_data.json"):
        with open("library_data.json", "r") as file :
            data = json.load(file)

        books = data["books"]
        issued_books = data["issued_books"]

#============= ADD BOOK ========================

def add_book():
    print("\n--- ADD NEW BOOK -----")

    book_id = input("Enter Book ID: ")

    for book in books:
        if book["id"] == book_id:
            print("Book ID already exists!")
            return

        name = input("Enter Book Name: ")
        author = input("Enter Author Name: ")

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
