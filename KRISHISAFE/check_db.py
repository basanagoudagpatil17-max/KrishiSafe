import sqlite3
import os

db_path = os.path.join(os.getcwd(), "pesticides.db")

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(pesticides)")
columns = cursor.fetchall()

print("\nPesticide Table Columns:")

for column in columns:
    print(column[1])

cursor.execute("SELECT COUNT(*) FROM pesticides")
total = cursor.fetchone()[0]

print("\nTotal pesticide records:", total)

cursor.execute("SELECT * FROM pesticides LIMIT 10")

print("\nFirst 10 Records:")

for record in cursor.fetchall():
    print(record)

conn.close()