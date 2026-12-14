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