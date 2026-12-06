import sqlite3

conn = sqlite3.connect("pesticides.db")
cursor = conn.cursor()

records = [
    ("Dimpropyridaz 120 g/L SL", "Dimpropyridaz",
     "Brinjal", "Not verified in PHI source", 3,
     "PHI_REFERENCE_ONLY"),

    ("Dimpropyridaz 120 g/L SL", "Dimpropyridaz",
     "Tomato", "Not verified in PHI source", 3,
     "PHI_REFERENCE_ONLY"),

    ("Dimpropyridaz 120 g/L SL", "Dimpropyridaz",
     "Chilli", "Not verified in PHI source", 3,
     "PHI_REFERENCE_ONLY"),

    ("Dimpropyridaz 120 g/L SL", "Dimpropyridaz",
     "Cotton", "Not verified in PHI source", 31,
     "PHI_REFERENCE_ONLY"),

    ("Dimpropyridaz 120 g/L SL", "Dimpropyridaz",
     "Cucumber", "Not verified in PHI source", 3,
     "PHI_REFERENCE_ONLY")
]

for record in records:
    cursor.execute("""
        SELECT id FROM pesticides
        WHERE name = ? AND crop = ?
    """, (record[0], record[2]))

    if cursor.fetchone() is None:
        cursor.execute("""
            INSERT INTO pesticides
            (name, active_ingredient, crop, purpose,
             phi_days, approval_status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, record)

conn.commit()

print("Pesticide records added successfully!")

cursor.execute("SELECT COUNT(*) FROM pesticides")
print("Total pesticide records:", cursor.fetchone()[0])

conn.close()