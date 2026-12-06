import sqlite3

conn = sqlite3.connect("pesticides.db")
cursor = conn.cursor()

cursor.execute("SELECT COUNT(*) FROM pesticides")
pesticide_total = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM review_queue")
pending_total = cursor.fetchone()[0]

print("===== KRISHISAFE DATABASE =====")
print("Pesticide records:", pesticide_total)
print("Pending review records:", pending_total)
print("Pending review range: 41-50")

conn.close()