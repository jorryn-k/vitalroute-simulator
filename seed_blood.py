from database.db import init_blood_db, get_connection
from services.blood import create_blood_request

init_blood_db()

groups = [
    "A+", "A-", "B+", "B-",
    "AB+", "AB-", "O+", "O-"
]

banks = {
    "Blood Bank A": [20, 5, 15, 4, 8, 2, 30, 6],
    "Blood Bank B": [15, 3, 10, 2, 5, 1, 20, 4],
    "Blood Bank C": [10, 2, 8, 1, 4, 1, 15, 3]
}

conn = get_connection()

for bank, quantities in banks.items():
    for group, units in zip(groups, quantities):
        conn.execute("""
            INSERT OR IGNORE INTO blood_inventory
            (blood_bank, blood_group, units)
            VALUES (?, ?, ?)
        """, (bank, group, units))

conn.commit()
conn.close()

create_blood_request(
    "Hospital A", "O+", 5, "Critical"
)

create_blood_request(
    "Hospital B", "A+", 3, "High"
)

create_blood_request(
    "Hospital C", "AB-", 10, "Medium"
)

print("Blood inventory and requests created.")
