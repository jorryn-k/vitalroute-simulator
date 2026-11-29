from database.db import (
    get_connection,
    init_db,
    init_blood_db
)

from services.tracking import init_tracking_db


confirmation = input(
    "Delete all simulation records? Type RESET: "
)

if confirmation != "RESET":
    print("Reset cancelled.")
    exit()


init_db()
init_blood_db()
init_tracking_db()

conn = get_connection()

try:

    conn.execute("BEGIN IMMEDIATE")

    tables = [
        "request_tracking",
        "blood_allocations",
        "dispatch_records",
        "blood_requests",
        "emergency_requests",
        "blood_inventory",
        "ambulances"
    ]

    for table in tables:

        conn.execute(f"DELETE FROM {table}")

    conn.commit()

    print("Simulation records cleared.")

except Exception:

    conn.rollback()
    raise

finally:

    conn.close()
