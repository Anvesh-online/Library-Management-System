import sqlite3

def add_book():

    name = input("Book Name: ")
    author = input("Author: ")
    category = input("Category: ")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO books(name,author,category,status) VALUES(?,?,?,?)",
        (name,author,category,"Available")
    )

    conn.commit()
    conn.close()

    print("Book Added Successfully")
    
    def show_books():
        
        conn = sqlite3.connect("library.db")
    
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")

    books = cursor.fetchall()

    for book in books:
        print(book)

    conn.close()