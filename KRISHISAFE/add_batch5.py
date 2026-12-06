import sqlite3

DB_NAME = "pesticides.db"

conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS review_queue (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    record_code TEXT UNIQUE,
    review_status TEXT,
    notes TEXT
)
""")

records = [
    (f"PENDING_REVIEW_{i:03d}",
     "PENDING",
     "Requires qualified expert verification")
    for i in range(41, 51)
]

cursor.executemany("""
INSERT OR IGNORE INTO review_queue
(record_code, review_status, notes)
VALUES (?, ?, ?)
""", records)

conn.commit()

cursor.execute("SELECT COUNT(*) FROM review_queue")
print("Pending review records:", cursor.fetchone()[0])

conn.close()