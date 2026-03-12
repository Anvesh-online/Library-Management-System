import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books(
    serial INTEGER PRIMARY KEY,
    name TEXT,
    author TEXT,
    category TEXT,
    status TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS members(
    id INTEGER PRIMARY KEY,
    name TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS issues(
    book_serial INTEGER,
    member_id INTEGER,
    issue_date TEXT,
    return_date TEXT
)
""")

conn.commit()
conn.close()