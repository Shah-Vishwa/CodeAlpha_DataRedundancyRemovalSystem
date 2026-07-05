import sqlite3

conn = sqlite3.connect('data.db')

cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT UNIQUE,
phone TEXT
)
''')

conn.commit()
conn.close()

print("Database Created Successfully")
