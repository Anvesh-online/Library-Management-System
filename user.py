import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()


def book_available():

    cursor.execute("SELECT * FROM books WHERE status='Available'")
    books = cursor.fetchall()

    for book in books:
        print(book)


def search_book():

    name = input("Enter book name: ")

    cursor.execute(
        "SELECT * FROM books WHERE title LIKE ?",
        ('%' + name + '%',)
    )

    results = cursor.fetchall()

    print("Search Results")
    for r in results:
        print(r)


def issue_book():

    book_id = input("Enter book ID: ")
    member_id = input("Enter member ID: ")

    cursor.execute(
        "INSERT INTO issues VALUES (?,?,?)",
        (book_id,member_id,"Issued")
    )

    cursor.execute(
        "UPDATE books SET status='Issued' WHERE id=?",
        (book_id,)
    )

    conn.commit()
    print("Book Issued")


def return_book():

    book_id = input("Enter book ID: ")

    cursor.execute(
        "UPDATE books SET status='Available' WHERE id=?",
        (book_id,)
    )

    conn.commit()
    print("Book Returned")


def pay_fine():

    fine = input("Enter fine amount: ")

    print("Fine Paid:", fine)
    
def issue_book():

    import sqlite3

    serial = input("Enter Book Serial: ")
    member = input("Enter Member ID: ")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO issues VALUES(?,?,date('now'),NULL)",
        (serial,member)
    )

    cursor.execute(
        "UPDATE books SET status='Issued' WHERE serial=?",
        (serial,)
    )

    conn.commit()
    conn.close()

    print("Book Issued")
def return_book():

    import sqlite3

    serial = input("Enter Book Serial: ")

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE books SET status='Available' WHERE serial=?",
        (serial,)
    )

    cursor.execute(
        "UPDATE issues SET return_date=date('now') WHERE book_serial=?",
        (serial,)
    )

    conn.commit()
    conn.close()

    print("Book Returned")    