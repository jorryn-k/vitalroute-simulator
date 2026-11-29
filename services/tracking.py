import secrets

from database.db import get_connection


def init_tracking_db():

    conn = get_connection()

    try:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS request_tracking (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                token TEXT UNIQUE NOT NULL,
                request_type TEXT NOT NULL
                    CHECK(request_type IN (
                        'Ambulance', 'Blood'
                    )),
                request_id INTEGER NOT NULL,
                UNIQUE(request_type, request_id)
            )
        """)

        conn.commit()

    finally:
        conn.close()


def create_tracking_code(request_type, request_id):

    token = "VR-" + secrets.token_hex(16).upper()

    conn = get_connection()

    try:

        conn.execute("""
            INSERT INTO request_tracking
            (token, request_type, request_id)
            VALUES (?, ?, ?)
        """, (token, request_type, request_id))

        conn.commit()

        return token

    finally:
        conn.close()


def track_request(token):

    conn = get_connection()

    try:

        tracking = conn.execute("""
            SELECT * FROM request_tracking
            WHERE token = ?
        """, (token.strip().upper(),)).fetchone()

        if tracking is None:
            return None

        request_id = tracking["request_id"]

        if tracking["request_type"] == "Ambulance":

            request = conn.execute("""
                SELECT
                    location,
                    emergency_type,
                    priority,
                    status,
                    created_at
                FROM emergency_requests
                WHERE id = ?
            """, (request_id,)).fetchone()

        else:

            request = conn.execute("""
                SELECT
                    blood_group,
                    units_required,
                    priority,
                    status,
                    created_at
                FROM blood_requests
                WHERE id = ?
            """, (request_id,)).fetchone()

        if request is None:
            return None

        result = dict(request)

        result["request_type"] = tracking["request_type"]

        return result

    finally:
        conn.close()
