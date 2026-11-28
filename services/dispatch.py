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
