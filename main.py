import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import sqlite3


# ---------- LOGIN FUNCTION ----------
def login():

    user = user_entry.get()
    password = pass_entry.get()

    if user == "adm" and password == "adm":
        open_admin_home()

    elif user == "user" and password == "user":
        open_user_home()

    else:
        messagebox.showerror("Error", "Invalid Login")


# ---------- ADMIN HOME PAGE ----------
def open_admin_home():

    admin = tk.Toplevel(window)
    admin.title("Admin Home Page")
    admin.geometry("500x400")

    tk.Label(admin, text="Admin Home Page",
             font=("Arial",16)).pack(pady=20)

    tk.Button(admin, text="Maintenance", width=20).pack(pady=5)

    tk.Button(admin, text="Reports",
              width=20,
              command=open_reports).pack(pady=5)

    tk.Button(admin, text="Transactions",
              width=20,
              command=open_transactions).pack(pady=5)

    tk.Button(admin, text="Logout",
              command=admin.destroy).pack(pady=20)


# ---------- USER HOME PAGE ----------
def open_user_home():

    user = tk.Toplevel(window)
    user.title("User Home Page")
    user.geometry("500x400")

    tk.Label(user, text="User Home Page",
             font=("Arial",16)).pack(pady=20)

    tk.Button(user, text="Transactions",
              width=20,
              command=open_transactions).pack(pady=10)

    tk.Button(user, text="Reports",
              width=20,
              command=open_reports).pack(pady=10)

    tk.Button(user, text="Logout",
              command=user.destroy).pack(pady=20)


# ---------- TRANSACTIONS PAGE ----------
def open_transactions():
    trans = tk.Toplevel(window)
    trans.title("Transactions")
    trans.geometry("500x400")

    tk.Label(trans, text="Transactions", font=("Arial", 16)).pack(pady=20)

    tk.Button(trans, text="Book Availability", width=20, command=book_availability).pack(pady=5)
    tk.Button(trans, text="Issue Book", width=20, command=issue_book).pack(pady=5)
    tk.Button(trans, text="Return Book", width=20, command=return_book).pack(pady=5)
    tk.Button(trans, text="Pay Fine", width=20, command=pay_fine).pack(pady=5)

# ---------- BOOK AVAILABILITY ----------
def book_availability():

    win = tk.Toplevel(window)
    win.title("Book Availability")
    win.geometry("400x250")

    tk.Label(win, text="Enter Book Name").pack()
    tk.Entry(win).pack()

    tk.Label(win, text="Enter Author").pack()
    tk.Entry(win).pack()

    tk.Button(win, text="Search").pack(pady=10)


# ---------- ISSUE BOOK ----------
def issue_book():

    win = tk.Toplevel(window)
    win.title("Issue Book")
    win.geometry("400x300")

    tk.Label(win, text="Book Name").pack()
    tk.Entry(win).pack()

    tk.Label(win, text="Author").pack()
    tk.Entry(win).pack()

    tk.Label(win, text="Issue Date").pack()
    tk.Entry(win).pack()

    tk.Label(win, text="Return Date").pack()
    tk.Entry(win).pack()

    tk.Button(win, text="Confirm").pack(pady=10)


# ---------- RETURN BOOK ----------
def return_book():

    win = tk.Toplevel(window)
    win.title("Return Book")
    win.geometry("400x300")

    tk.Label(win, text="Book Name").pack()
    tk.Entry(win).pack()

    tk.Label(win, text="Serial No").pack()
    tk.Entry(win).pack()

    tk.Label(win, text="Return Date").pack()
    tk.Entry(win).pack()

    tk.Button(win, text="Confirm").pack(pady=10)


# ---------- PAY FINE ----------
def pay_fine():

    win = tk.Toplevel(window)
    win.title("Pay Fine")
    win.geometry("400x300")

    tk.Label(win, text="Book Name").pack()
    tk.Entry(win).pack()

    tk.Label(win, text="Fine Amount").pack()
    tk.Entry(win).pack()

    tk.Button(win, text="Pay").pack(pady=10)


# ---------- REPORTS PAGE ----------
def open_reports():

    rep = tk.Toplevel(window)
    rep.title("Reports")
    rep.geometry("500x350")

    tk.Label(rep, text="Available Reports",
             font=("Arial",16)).pack(pady=20)

    tk.Button(rep, text="Master List of Books",
          width=25,
          command=show_books).pack(pady=5)

    tk.Button(rep, text="Master List of Movies",
              width=25).pack(pady=5)

    tk.Button(rep, text="Master List of Memberships",
              width=25).pack(pady=5)

    tk.Button(rep, text="Active Issues",
              width=25).pack(pady=5)

    tk.Button(rep, text="Overdue Returns",
              width=25).pack(pady=5)

    tk.Button(rep, text="Pending Issue Requests",
              width=25).pack(pady=5)


# ---------- MAIN LOGIN WINDOW ----------
window = tk.Tk()
window.title("Library Management System")
window.geometry("400x300")

tk.Label(window,
         text="Library Management System",
         font=("Arial",16)).pack(pady=15)

tk.Label(window, text="User ID").pack()
user_entry = tk.Entry(window)
user_entry.pack()

tk.Label(window, text="Password").pack()
pass_entry = tk.Entry(window, show="*")
pass_entry.pack()

tk.Button(window, text="Login",
          command=login).pack(pady=10)

tk.Button(window, text="Cancel",
          command=window.destroy).pack()

window.mainloop()

def show_books():

    report = tk.Toplevel(window)
    report.title("Master List of Books")
    report.geometry("800x400")

    table = ttk.Treeview(report)

    table["columns"] = ("Serial","Name","Author","Category","Status")

    table.column("#0", width=0, stretch=tk.NO)
    table.column("Serial", anchor=tk.CENTER, width=80)
    table.column("Name", anchor=tk.CENTER, width=150)
    table.column("Author", anchor=tk.CENTER, width=150)
    table.column("Category", anchor=tk.CENTER, width=120)
    table.column("Status", anchor=tk.CENTER, width=100)

    table.heading("#0", text="")
    table.heading("Serial", text="Serial No")
    table.heading("Name", text="Book Name")
    table.heading("Author", text="Author Name")
    table.heading("Category", text="Category")
    table.heading("Status", text="Status")

    table.pack(fill="both", expand=True)

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")

    rows = cursor.fetchall()

    for row in rows:
        table.insert("", "end", values=row)

    conn.close()
    def book_availability():
        
     win = tk.Toplevel(window)
    win.title("Book Availability")
    win.geometry("800x400")

    tk.Label(win, text="Book Availability", font=("Arial", 16)).pack(pady=10)

    table = ttk.Treeview(
        win,
        columns=("Serial", "Name", "Author", "Category", "Status"),
        show="headings"
    )

    table.heading("Serial", text="Serial No")
    table.heading("Name", text="Book Name")
    table.heading("Author", text="Author Name")
    table.heading("Category", text="Category")
    table.heading("Status", text="Status")

    table.column("Serial", width=100, anchor="center")
    table.column("Name", width=180, anchor="center")
    table.column("Author", width=180, anchor="center")
    table.column("Category", width=150, anchor="center")
    table.column("Status", width=100, anchor="center")

    table.pack(fill="both", expand=True, padx=20, pady=10)

    conn = sqlite3.connect("library.db")
    cursor = conn.cursor()

    cursor.execute("SELECT serial, name, author, category, status FROM books WHERE status='Available'")
    rows = cursor.fetchall()

    for row in rows:
        table.insert("", "end", values=row)

    conn.close()

    tk.Button(win, text="Back", command=win.destroy).pack(pady=10)
    def issue_book():

     win = tk.Toplevel(window)
    win.title("Issue Book")
    win.geometry("400x300")

    tk.Label(win, text="Issue Book", font=("Arial",16)).pack(pady=10)

    tk.Label(win, text="Book Serial Number").pack()
    serial_entry = tk.Entry(win)
    serial_entry.pack()

    tk.Label(win, text="Member ID").pack()
    member_entry = tk.Entry(win)
    member_entry.pack()

    def confirm_issue():

        serial = serial_entry.get()
        member = member_entry.get()

        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO issues VALUES (?, ?, date('now'), NULL)",
            (serial, member)
        )

        cursor.execute(
            "UPDATE books SET status='Issued' WHERE serial=?",
            (serial,)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo("Success","Book Issued Successfully")

    tk.Button(win, text="Confirm Issue", command=confirm_issue).pack(pady=15)

    tk.Button(win, text="Cancel", command=win.destroy).pack()
    
    def return_book():

     win = tk.Toplevel(window)
    win.title("Return Book")
    win.geometry("400x300")

    tk.Label(win, text="Return Book", font=("Arial",16)).pack(pady=10)

    tk.Label(win, text="Book Serial Number").pack()
    serial_entry = tk.Entry(win)
    serial_entry.pack()

    def confirm_return():

        serial = serial_entry.get()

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

        messagebox.showinfo("Success","Book Returned Successfully")

    tk.Button(win, text="Confirm Return", command=confirm_return).pack(pady=15)

    tk.Button(win, text="Cancel", command=win.destroy).pack()
    
    def pay_fine():

     win = tk.Toplevel(window)
    win.title("Pay Fine")
    win.geometry("400x300")

    tk.Label(win, text="Pay Fine", font=("Arial",16)).pack(pady=10)

    tk.Label(win, text="Book Serial Number").pack()
    serial_entry = tk.Entry(win)
    serial_entry.pack()

    tk.Label(win, text="Member ID").pack()
    member_entry = tk.Entry(win)
    member_entry.pack()

    result_label = tk.Label(win, text="")
    result_label.pack(pady=10)

    def calculate_fine():

        serial = serial_entry.get()
        member = member_entry.get()

        conn = sqlite3.connect("library.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT issue_date, return_date FROM issues WHERE book_serial=? AND member_id=?",
            (serial, member)
        )

        data = cursor.fetchone()

        if data is None:
            messagebox.showerror("Error", "Record not found")
            return

        issue_date, return_date = data

        if return_date is None:
            messagebox.showinfo("Info", "Book not returned yet")
            return

        from datetime import datetime

        issue = datetime.strptime(issue_date, "%Y-%m-%d")
        ret = datetime.strptime(return_date, "%Y-%m-%d")

        days = (ret - issue).days

        allowed_days = 7

        if days > allowed_days:
            fine = (days - allowed_days) * 10
        else:
            fine = 0

        result_label.config(text=f"Fine Amount: ₹{fine}")

        conn.close()

    tk.Button(win, text="Calculate Fine", command=calculate_fine).pack(pady=10)

    tk.Button(win, text="Close", command=win.destroy).pack()