import sqlite3

conn = sqlite3.connect("todo.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS todos(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    priority TEXT DEFAULT 'Medium',
    due_date TEXT,
    status TEXT DEFAULT 'Not Started',
    created_at TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully")