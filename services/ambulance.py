from database.db import get_connection


def add_ambulance(registration, driver_name, location,
                  latitude, longitude):

    conn = get_connection()

    try:
        cursor = conn.execute("""
            INSERT INTO ambulances
            (registration, driver_name, location,
             latitude, longitude)
            VALUES (?, ?, ?, ?, ?)
        """, (registration, driver_name, location,
              latitude, longitude))

        conn.commit()
        return cursor.lastrowid

    finally:
        conn.close()


def get_ambulances():
    conn = get_connection()

    rows = conn.execute("""
        SELECT * FROM ambulances ORDER BY id
    """).fetchall()

    conn.close()
    return [dict(row) for row in rows]


def get_available_ambulances():
    conn = get_connection()

    rows = conn.execute("""
        SELECT * FROM ambulances
        WHERE status = 'Available'
    """).fetchall()

    conn.close()
    return [dict(row) for row in rows]


def update_ambulance_status(ambulance_id, status):

    if status not in ("Available", "Unavailable"):
        raise ValueError("Invalid manual status change")

    conn = get_connection()

    try:
        cursor = conn.execute("""
            UPDATE ambulances
            SET status = ?
            WHERE id = ?
            AND status != 'Dispatched'
        """, (status, ambulance_id))

        conn.commit()
        return cursor.rowcount == 1

    finally:
        conn.close()
