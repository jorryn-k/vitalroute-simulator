from database.db import get_connection


def get_dispatch_records():
    conn = get_connection()

    rows = conn.execute("""
        SELECT
            d.id,
            d.request_id,
            r.patient_name,
            r.emergency_type,
            r.priority,
            r.location AS emergency_location,
            a.registration,
            a.driver_name,
            d.status,
            d.dispatched_at
        FROM dispatch_records d

        JOIN emergency_requests r
            ON d.request_id = r.id

        JOIN ambulances a
            ON d.ambulance_id = a.id

        ORDER BY d.id DESC
    """).fetchall()

    conn.close()
    return [dict(row) for row in rows]


from math import radians, sin, cos, sqrt, asin


def calculate_distance(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(
        radians, [lat1, lon1, lat2, lon2]
    )

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1) * cos(lat2)
        * sin(dlon / 2) ** 2
    )

    return 6371 * 2 * asin(sqrt(min(1, a)))


def dispatch_next():
    conn = get_connection()

    try:
        conn.execute("BEGIN IMMEDIATE")

        request = conn.execute("""
            SELECT * FROM emergency_requests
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
            return {"message": "No pending requests."}

        ambulances = conn.execute("""
            SELECT * FROM ambulances
            WHERE status = 'Available'
        """).fetchall()

        if not ambulances:
            return {
                "message": "No ambulances available."
            }

        def distance(ambulance):
            return calculate_distance(
                request["latitude"],
                request["longitude"],
                ambulance["latitude"],
                ambulance["longitude"]
            )

        nearest = min(ambulances, key=distance)

        conn.execute("""
            INSERT INTO dispatch_records
            (request_id, ambulance_id)
            VALUES (?, ?)
        """, (request["id"], nearest["id"]))

        conn.execute("""
            UPDATE emergency_requests
            SET status = 'Assigned'
            WHERE id = ?
        """, (request["id"],))

        conn.execute("""
            UPDATE ambulances
            SET status = 'Dispatched'
            WHERE id = ?
        """, (nearest["id"],))

        conn.commit()

        return {
            "message": "Ambulance assigned successfully.",
            "request_id": request["id"],
            "ambulance": nearest["registration"],
            "priority": request["priority"],
            "distance_km": round(distance(nearest), 2)
        }

    finally:
        conn.close()


def update_dispatch_status(dispatch_id, new_status):
    conn = get_connection()

    try:
        conn.execute("BEGIN IMMEDIATE")

        record = conn.execute("""
            SELECT * FROM dispatch_records
            WHERE id = ?
        """, (dispatch_id,)).fetchone()

        if record is None:
            return "Dispatch record not found."

        transitions = {
            "Assigned": "In Transit",
            "In Transit": "Completed"
        }

        if transitions.get(record["status"]) != new_status:
            return "Invalid status transition."

        conn.execute("""
            UPDATE dispatch_records
            SET status = ?
            WHERE id = ?
        """, (new_status, dispatch_id))

        conn.execute("""
            UPDATE emergency_requests
            SET status = ?
            WHERE id = ?
        """, (new_status, record["request_id"]))

        if new_status == "Completed":
            conn.execute("""
                UPDATE ambulances
                SET status = 'Available'
                WHERE id = ?
            """, (record["ambulance_id"],))

        conn.commit()

        return "Status updated successfully."

    finally:
        conn.close()
