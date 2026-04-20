import sqlite3

conn = sqlite3.connect("database/scm.db")

with open("database/scm.sql", "r") as f:
    conn.executescript(f.read())

conn.close()

print("✅ Database created successfully")