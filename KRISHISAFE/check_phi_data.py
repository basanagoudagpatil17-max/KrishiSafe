import sqlite3
import os

db_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "pesticides.db"
)

conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

cursor.execute("""
    SELECT name, crop, phi_days, approval_status
    FROM pesticides
    ORDER BY name, crop
""")

records = cursor.fetchall()

print("\n===== KRISHISAFE PHI DATABASE CHECK =====")

print("Total records:", len(records))

for record in records:
    print("\nProduct:", record["name"])
    print("Crop:", record["crop"])
    print("PHI days:", record["phi_days"])
    print("Status:", record["approval_status"])

print("\n===== CHECK COMPLETED =====")

conn.close()