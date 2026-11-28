from database.db import get_connection

BLOOD_GROUPS = [
    "A+", "A-", "B+", "B-",
    "AB+", "AB-", "O+", "O-"
]


def create_blood_request(hospital, blood_group,
                         units, priority):

    if not hospital.strip():
        raise ValueError("Hospital is required")

    if blood_group not in BLOOD_GROUPS:
        raise ValueError("Invalid blood group")

    if not isinstance(units, int) or units <= 0:
        raise ValueError("Invalid number of units")

    if priority not in (
        "Critical", "High", "Medium", "Low"
    ):
        raise ValueError("Invalid priority")

    conn = get_connection()

    try:
        cursor = conn.execute("""
            INSERT INTO blood_requests
            (hospital, blood_group,
             units_required, priority)
            VALUES (?, ?, ?, ?)
        """, (hospital, blood_group, units, priority))

        conn.commit()
        return cursor.lastrowid

    finally:
        conn.close()


def get_blood_inventory():
    conn = get_connection()

    rows = conn.execute("""
        SELECT * FROM blood_inventory
        ORDER BY blood_bank, blood_group
    """).fetchall()

    conn.close()
    return [dict(row) for row in rows]


def get_blood_requests():
    conn = get_connection()

    rows = conn.execute("""
        SELECT * FROM blood_requests
        ORDER BY id DESC
    """).fetchall()

    conn.close()
    return [dict(row) for row in rows]


def get_blood_allocations():
    conn = get_connection()

    rows = conn.execute("""
        SELECT
            a.id,
            r.hospital,
            r.blood_group,
            i.blood_bank,
            a.units_allocated,
            r.status,
            a.allocated_at
        FROM blood_allocations a
        JOIN blood_requests r
            ON a.request_id = r.id
        JOIN blood_inventory i
            ON a.inventory_id = i.id
        ORDER BY a.id DESC
    """).fetchall()

    conn.close()
    return [dict(row) for row in rows]


def allocate_blood():
    conn = get_connection()

    try:
        conn.execute("BEGIN IMMEDIATE")

        request = conn.execute("""
            SELECT * FROM blood_requests
            WHERE status = 'Pending'
            ORDER BY
                CASE priority
                    WHEN 'Critical' THEN 1
                    WHEN 'High' THEN 2
                    WHEN 'Medium' THEN 3
                    WHEN 'Low' THEN 4
                END,
                created_at, id
            LIMIT 1
        """).fetchone()

        if request is None:
            return {"message": "No pending blood requests."}

        stock = conn.execute("""
            SELECT * FROM blood_inventory
            WHERE blood_group = ?
            AND units >= ?
            ORDER BY units DESC, id ASC
            LIMIT 1
        """, (
            request["blood_group"],
            request["units_required"]
        )).fetchone()

        if stock is None:
            return {
                "message": "Insufficient blood stock.",
                "request_id": request["id"],
                "blood_group": request["blood_group"]
            }

        units = request["units_required"]

        conn.execute("""
            UPDATE blood_inventory
            SET units = units - ?
            WHERE id = ?
        """, (units, stock["id"]))

        conn.execute("""
            INSERT INTO blood_allocations
            (request_id, inventory_id, units_allocated)
            VALUES (?, ?, ?)
        """, (request["id"], stock["id"], units))

        conn.execute("""
            UPDATE blood_requests
            SET status = 'Allocated'
            WHERE id = ?
        """, (request["id"],))

        conn.commit()

        return {
            "message": "Blood allocated successfully.",
            "hospital": request["hospital"],
            "blood_group": request["blood_group"],
            "blood_bank": stock["blood_bank"],
            "units_allocated": units,
            "remaining_stock": stock["units"] - units
        }

    finally:
        conn.close()


def restock_blood(inventory_id, units):

    if not isinstance(units, int) or units <= 0:
        raise ValueError("Units must be a positive integer")

    conn = get_connection()

    try:
        cursor = conn.execute("""
            UPDATE blood_inventory
            SET units = units + ?
            WHERE id = ?
        """, (units, inventory_id))

        conn.commit()
        return cursor.rowcount == 1

    finally:
        conn.close()


def complete_blood_request(request_id):
    conn = get_connection()

    try:
        cursor = conn.execute("""
            UPDATE blood_requests
            SET status = 'Completed'
            WHERE id = ?
            AND status = 'Allocated'
        """, (request_id,))

        conn.commit()
        return cursor.rowcount == 1

    finally:
        conn.close()
