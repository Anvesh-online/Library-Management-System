import tkinter as tk
from tkinter import messagebox

def login():

    user = user_entry.get()
    password = pass_entry.get()

    if user == "adm" and password == "adm":
        messagebox.showinfo("Login", "Admin Login Successful")

    elif user == "user" and password == "user":
        messagebox.showinfo("Login", "User Login Successful")

    else:
        messagebox.showerror("Error", "Invalid Login")


window = tk.Tk()
window.title("Library Management System")
window.geometry("400x250")

title = tk.Label(window,text="Library Management System",font=("Arial",16))
title.pack(pady=10)

tk.Label(window,text="User ID").pack()
user_entry = tk.Entry(window)
user_entry.pack()

tk.Label(window,text="Password").pack()
pass_entry = tk.Entry(window,show="*")
pass_entry.pack()

tk.Button(window,text="Login",command=login).pack(pady=10)
tk.Button(window,text="Cancel",command=window.destroy).pack()

window.mainloop()