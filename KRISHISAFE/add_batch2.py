import sqlite3
import os

db_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "pesticides.db"
)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Batch 2: Records 11-20

records = [

    ("Diafenthiuron 47.8% SC",
     "Diafenthiuron",
     "Cotton",
     "Target pest: verify approved label",
     44,
     "CIB_RC_445_PHI_REFERENCE_ONLY"),

    ("Diafenthiuron 47.8% SC",
     "Diafenthiuron",
     "Potato",
     "Target pest: verify approved label",
     44,
     "CIB_RC_445_PHI_REFERENCE_ONLY"),

    ("Diafenthiuron 47.8% SC",
     "Diafenthiuron",
     "Soybean",
     "Target pest: verify approved label",
     44,
     "CIB_RC_445_PHI_REFERENCE_ONLY"),

    ("Dinotefuran 11% + Pymetrozine 36% WG",
     "Dinotefuran + Pymetrozine",
     "Rice",
     "Target pest: verify approved label",
     36,
     "CIB_RC_445_PHI_REFERENCE_ONLY"),

    ("Fipronil 8% + Pymetrozine 35% WG",
     "Fipronil + Pymetrozine",
     "Paddy",
     "Target pest: verify approved label",
     36,
     "CIB_RC_446_PHI_REFERENCE_ONLY"),

    ("Tolfenpyrad 15% + Bifenthrin 7.5% SE",
     "Tolfenpyrad + Bifenthrin",
     "Paddy",
     "Target pest: verify approved label",
     35,
     "CIB_RC_446_PHI_REFERENCE_ONLY"),

    ("Fipronil 2.50% + Propargite 35.00% SE",
     "Fipronil + Propargite",
     "Chilli",
     "Target pest: verify approved label",
     20,
     "CIB_RC_447_PHI_REFERENCE_ONLY"),

    ("Emamectin benzoate 1.1% + Diafenthiuron 30% SC",
     "Emamectin benzoate + Diafenthiuron",
     "Cotton",
     "Target pest: verify approved label",
     38,
     "CIB_RC_447_PHI_REFERENCE_ONLY"),

    ("Emamectin benzoate 1.1% + Diafenthiuron 30% SC",
     "Emamectin benzoate + Diafenthiuron",
     "Brinjal",
     "Target pest: verify approved label",
     8,
     "CIB_RC_447_PHI_REFERENCE_ONLY"),

    ("Fluxametamide 3.8% + Pyridaben 9.5% SC",
     "Fluxametamide + Pyridaben",
     "Tomato",
     "Target pest: verify approved label",
     5,
     "CIB_RC_447_PHI_REFERENCE_ONLY")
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

print("\n===== KRISHISAFE BATCH 2 =====")
print("New records added:", added)
print("Duplicates skipped:", skipped)
print("Total database records:", total)
print("Target: 75 crop-wise records")

conn.close()