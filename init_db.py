import sqlite3

conn = sqlite3.connect('progress.db')           # Create a new database file named 'database.db' if it doesn't exist, or connect to it if it does exist.
with open("schema.sql", encoding="utf-8") as f: # Encoding="utf-8" ensures that the file is read correctly, especially if it contains non-ASCII characters.
    conn.executescript(f.read())                #  run the SQL commands in the schema.sql file to set up the database schema (tables, indexes, etc.).      
conn.commit()
conn.close()
print("Database initialized successfully.")