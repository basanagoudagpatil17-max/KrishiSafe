import sqlite3
import os

# Connect to the database in the KRISHISAFE folder
db_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "pesticides.db"
)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Batch 3: 10 crop-wise PHI reference entries
records = [
    (
        "Diafenthiuron 48.0% + Dinotefuran 8.0% WG",
        "Diafenthiuron 48.0% + Dinotefuran 8.0%",
        "Brinjal",
        "Target pest: verify approved product label",
        3,
        "CIB_RC_452_PHI_REFERENCE_ONLY"
    ),
    (
        "Diafenthiuron 48.0% + Dinotefuran 8.0% WG",
        "Diafenthiuron 48.0% + Dinotefuran 8.0%",
        "Cotton",
        "Target pest: verify approved product label",
        43,
        "CIB_RC_452_PHI_REFERENCE_ONLY"
    ),
    (
        "Fluxametamide 5.81% + Bifenthrin 5.81% EC",
        "Fluxametamide 5.81% + Bifenthrin 5.81%",
        "Brinjal",
        "Target pest: verify approved product label",
        7,
        "CIB_RC_452_PHI_REFERENCE_ONLY"
    ),
    (
        "Fluxametamide 5.81% + Bifenthrin 5.81% EC",
        "Fluxametamide 5.81% + Bifenthrin 5.81%",
        "Tomato",
        "Target pest: verify approved product label",
        7,
        "CIB_RC_452_PHI_REFERENCE_ONLY"
    ),
    (
        "Fluxametamide 5.81% + Bifenthrin 5.81% EC",
        "Fluxametamide 5.81% + Bifenthrin 5.81%",
        "Chilli",
        "Target pest: verify approved product label",
        7,
        "CIB_RC_452_PHI_REFERENCE_ONLY"
    ),
    (
        "Fluxametamide 5.81% + Bifenthrin 5.81% EC",
        "Fluxametamide 5.81% + Bifenthrin 5.81%",
        "Cabbage",
        "Target pest: verify approved product label",
        8,
        "CIB_RC_452_PHI_REFERENCE_ONLY"
    ),
    (
        "Spirotetramat 15.31% OD",
        "Spirotetramat 15.31%",
        "Brinjal",
        "Target pest: verify approved product label",
        5,
        "CIB_RC_452_PHI_REFERENCE_ONLY"
    ),
    (
        "Indoxacarb 5% + Fipronil 5% SC",
        "Indoxacarb 5% + Fipronil 5%",
        "Tomato",
        "Target pest: verify approved product label",
        24,
        "CIB_RC_452_PHI_REFERENCE_ONLY"
    ),
    (
        "Fipronil 15% + Chlorantraniliprole 5% SC",
        "Fipronil 15% + Chlorantraniliprole 5%",
        "Rice",
        "Target pest: verify approved product label",
        49,
        "CIB_RC_453_PHI_REFERENCE_ONLY"
    ),
    (
        "Pymetrozine 30% + Tebuconazole 37% WG",
        "Pymetrozine 30% + Tebuconazole 37%",
        "Rice",
        "Target pest: verify approved product label",
        33,
        "CIB_RC_453_PHI_REFERENCE_ONLY"
    )
]

added = 0
skipped = 0

for record in records:
    name, active_ingredient, crop, purpose, phi_days, approval_status = record

    cursor.execute("""
        SELECT id FROM pesticides
        WHERE LOWER(TRIM(name)) = LOWER(TRIM(?))
        AND LOWER(TRIM(crop)) = LOWER(TRIM(?))
    """, (name, crop))

    existing = cursor.fetchone()

    if existing:
        print(f"Skipped duplicate: {name} - {crop}")
        skipped += 1
    else:
        cursor.execute("""
            INSERT INTO pesticides
            (name, active_ingredient, crop, purpose, phi_days, approval_status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, record)

        print(f"Added: {name} - {crop}")
        added += 1

conn.commit()

cursor.execute("SELECT COUNT(*) FROM pesticides")
total = cursor.fetchone()[0]

print("\n========== BATCH 3 RESULT ==========")
print("Records added:", added)
print("Duplicates skipped:", skipped)
print("Total database records:", total)

conn.close()