from database.db import get_connection


def create_request(patient_name, location,
                   latitude, longitude,
                   emergency_type, priority):

    if not all([
        patient_name.strip(),
        location.strip(),
        emergency_type.strip()
    ]):
        raise ValueError("All fields are required")

    if priority not in ("Critical", "High", "Medium", "Low"):
        raise ValueError("Invalid priority")

    if not (-90 <= latitude <= 90):
        raise ValueError("Invalid latitude")

    if not (-180 <= longitude <= 180):
        raise ValueError("Invalid longitude")

    conn = get_connection()

    try:
        cursor = conn.execute("""
            INSERT INTO emergency_requests
            (patient_name, location, latitude,
             longitude, emergency_type, priority)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (patient_name, location, latitude,
              longitude, emergency_type, priority))

        conn.commit()
        return cursor.lastrowid

    finally:
        conn.close()


def get_requests():
    conn = get_connection()

    rows = conn.execute("""
        SELECT * FROM emergency_requests
        ORDER BY id DESC
    """).fetchall()

    conn.close()
    return [dict(row) for row in rows]


def get_pending_requests():
    conn = get_connection()

    rows = conn.execute("""
        SELECT * FROM emergency_requests
        WHERE status = 'Pending'
        ORDER BY
            CASE priority
                WHEN 'Critical' THEN 1
                WHEN 'High' THEN 2
                WHEN 'Medium' THEN 3
                WHEN 'Low' THEN 4
            END,
            created_at ASC,
            id ASC
    """).fetchall()

    conn.close()
    return [dict(row) for row in rows]
