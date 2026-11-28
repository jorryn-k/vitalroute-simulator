import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "vitalroute.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_connection()

    conn.executescript("""
        CREATE TABLE IF NOT EXISTS ambulances (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            registration TEXT UNIQUE NOT NULL,
            driver_name TEXT NOT NULL,
            location TEXT NOT NULL,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            status TEXT NOT NULL DEFAULT 'Available'
                CHECK(status IN (
                    'Available', 'Dispatched',
                    'Unavailable'
                ))
        );

        CREATE TABLE IF NOT EXISTS emergency_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            location TEXT NOT NULL,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            emergency_type TEXT NOT NULL,
            priority TEXT NOT NULL
                CHECK(priority IN (
                    'Critical', 'High', 'Medium', 'Low'
                )),
            status TEXT NOT NULL DEFAULT 'Pending'
                CHECK(status IN (
                    'Pending', 'Assigned',
                    'In Transit', 'Completed'
                )),
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS dispatch_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            request_id INTEGER NOT NULL,
            ambulance_id INTEGER NOT NULL,
            dispatched_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            status TEXT NOT NULL DEFAULT 'Assigned'
                CHECK(status IN (
                    'Assigned', 'In Transit', 'Completed'
                )),
            FOREIGN KEY (request_id)
                REFERENCES emergency_requests(id),
            FOREIGN KEY (ambulance_id)
                REFERENCES ambulances(id)
        );

        CREATE UNIQUE INDEX IF NOT EXISTS active_request
        ON dispatch_records(request_id)
        WHERE status != 'Completed';

        CREATE UNIQUE INDEX IF NOT EXISTS active_ambulance
        ON dispatch_records(ambulance_id)
        WHERE status != 'Completed';
    """)

    conn.commit()
    conn.close()


def init_blood_db():
    conn = get_connection()

    conn.executescript("""
        CREATE TABLE IF NOT EXISTS blood_inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            blood_bank TEXT NOT NULL,
            blood_group TEXT NOT NULL,
            units INTEGER NOT NULL CHECK(units >= 0),
            UNIQUE(blood_bank, blood_group)
        );

        CREATE TABLE IF NOT EXISTS blood_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            hospital TEXT NOT NULL,
            blood_group TEXT NOT NULL,
            units_required INTEGER NOT NULL
                CHECK(units_required > 0),
            priority TEXT NOT NULL
                CHECK(priority IN (
                    'Critical', 'High', 'Medium', 'Low'
                )),
            status TEXT DEFAULT 'Pending'
                CHECK(status IN (
                    'Pending', 'Allocated', 'Completed'
                )),
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS blood_allocations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            request_id INTEGER UNIQUE NOT NULL,
            inventory_id INTEGER NOT NULL,
            units_allocated INTEGER NOT NULL
                CHECK(units_allocated > 0),
            allocated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (request_id)
                REFERENCES blood_requests(id),
            FOREIGN KEY (inventory_id)
                REFERENCES blood_inventory(id)
        );
    """)

    conn.commit()
    conn.close()
