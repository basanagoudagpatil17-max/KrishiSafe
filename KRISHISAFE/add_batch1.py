import sqlite3
import os

db_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "pesticides.db"
)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

records = [
    ("Benzpyrimoxan 10% + Thiamethoxam 3.3% SC",
     "Benzpyrimoxan + Thiamethoxam",
     "Rice", "Not specified in PHI reference", 30,
     "PHI_REFERENCE_ONLY"),

    ("Cyclaniliprole 7.4% SL",
     "Cyclaniliprole",
     "Rice", "Not specified in PHI reference", 30,
     "PHI_REFERENCE_ONLY"),

    ("Tetraniliprole 10.08% + Thiacloprid 30.25% SC",
     "Tetraniliprole + Thiacloprid",
     "Rice", "Not specified in PHI reference", 43,
     "PHI_REFERENCE_ONLY"),

    ("Acequinocyl 15% SC",
     "Acequinocyl",
     "Rose", "Not specified in PHI reference", 10,
     "PHI_REFERENCE_ONLY"),

    ("Dimpropyridaz 120 g/L SL",
     "Dimpropyridaz",
     "Brinjal", "Not specified in PHI reference", 3,
     "PHI_REFERENCE_ONLY"),

    ("Dimpropyridaz 120 g/L SL",
     "Dimpropyridaz",
     "Tomato", "Not specified in PHI reference", 3,
     "PHI_REFERENCE_ONLY"),

    ("Dimpropyridaz 120 g/L SL",
     "Dimpropyridaz",
     "Chilli", "Not specified in PHI reference", 3,
     "PHI_REFERENCE_ONLY"),

    ("Dimpropyridaz 120 g/L SL",
     "Dimpropyridaz",
     "Cotton", "Not specified in PHI reference", 31,
     "PHI_REFERENCE_ONLY"),

    ("Dimpropyridaz 120 g/L SL",
     "Dimpropyridaz",
     "Cucumber", "Not specified in PHI reference", 3,
     "PHI_REFERENCE_ONLY"),

    ("Spirotetramat 15.31% OD",
     "Spirotetramat",
     "Cabbage", "Not specified in PHI reference", 7,
     "PHI_REFERENCE_ONLY")
]

added = 0
skipped = 0

for record in records:

    cursor.execute("""
        SELECT id FROM pesticides
        WHERE LOWER(TRIM(name)) = LOWER(TRIM(?))
        AND LOWER(TRIM(crop)) = LOWER(TRIM(?))
    """, (record[0], record[2]))

    if cursor.fetchone() is None:

        cursor.execute("""
            INSERT INTO pesticides
            (name, active_ingredient, crop, purpose,
             phi_days, approval_status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, record)

        added += 1
    else:
        skipped += 1

conn.commit()

cursor.execute("SELECT COUNT(*) FROM pesticides")
total = cursor.fetchone()[0]

print("\n===== KRISHISAFE BATCH 1 =====")
print("Records added:", added)
print("Duplicates skipped:", skipped)
print("Total database records:", total)
print("Batch target: 75 crop-wise records")

conn.close()