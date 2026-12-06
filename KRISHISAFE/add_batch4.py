import sqlite3
import os

db_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "pesticides.db"
)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Next 10 crop-wise PHI reference records

records = [
    (
        "Difenoconazole 6% + Validamycin 6% SC",
        "Difenoconazole + Validamycin",
        "Rice",
        "Fungicide; target disease verify approved label",
        40,
        "CIB_65TH_PHI_REFERENCE_ONLY"
    ),
    (
        "Tribasic copper sulphate 34.5% SC",
        "Tribasic copper sulphate",
        "Chilli",
        "Fungicide; target disease verify approved label",
        16,
        "CIB_65TH_PHI_REFERENCE_ONLY"
    ),
    (
        "Tribasic copper sulphate 34.5% SC",
        "Tribasic copper sulphate",
        "Cucumber",
        "Fungicide; target disease verify approved label",
        20,
        "CIB_65TH_PHI_REFERENCE_ONLY"
    ),
    (
        "Fluopyram 21.37% + Trifloxystrobin 21.37% SC",
        "Fluopyram + Trifloxystrobin",
        "Rice",
        "Fungicide; target disease verify approved label",
        32,
        "CIB_65TH_PHI_REFERENCE_ONLY"
    ),
    (
        "Fluopyram 21.37% + Trifloxystrobin 21.37% SC",
        "Fluopyram + Trifloxystrobin",
        "Chilli",
        "Fungicide; target disease verify approved label",
        5,
        "CIB_65TH_PHI_REFERENCE_ONLY"
    ),
    (
        "Fluopyram 21.37% + Trifloxystrobin 21.37% SC",
        "Fluopyram + Trifloxystrobin",
        "Onion",
        "Fungicide; target disease verify approved label",
        30,
        "CIB_65TH_PHI_REFERENCE_ONLY"
    ),
    (
        "Copper Oxychloride 47% + Metalaxyl 8% WP",
        "Copper Oxychloride + Metalaxyl",
        "Potato",
        "Fungicide; target disease verify approved label",
        34,
        "CIB_65TH_PHI_REFERENCE_ONLY"
    ),
    (
        "Pyraclostrobin 10% + Thifluzamide 10% SC",
        "Pyraclostrobin + Thifluzamide",
        "Rice",
        "Fungicide; target disease verify approved label",
        18,
        "CIB_65TH_PHI_REFERENCE_ONLY"
    ),
    (
        "Prochloraz 24.4% + Tebuconazole 12.1%",
        "Prochloraz + Tebuconazole",
        "Chilli",
        "Fungicide; target disease verify approved label",
        5,
        "CIB_65TH_PHI_REFERENCE_ONLY"
    ),
    (
        "Azoxystrobin 20% + Thifluzamide 15% SC",
        "Azoxystrobin + Thifluzamide",
        "Rice",
        "Fungicide; target disease verify approved label",
        28,
        "CIB_65TH_PHI_REFERENCE_ONLY"
    )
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

        print("Added:", record[0], "-", record[2])
        added += 1

    else:
        print("Skipped duplicate:", record[0], "-", record[2])
        skipped += 1

conn.commit()

cursor.execute("SELECT COUNT(*) FROM pesticides")
total = cursor.fetchone()[0]

print("\n===== KRISHISAFE BATCH RESULT =====")
print("New records added:", added)
print("Duplicates skipped:", skipped)
print("Total database records:", total)

conn.close()