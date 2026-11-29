from database.db import get_connection


def initialise_demo_data():

    conn = get_connection()

    try:
        conn.execute("BEGIN IMMEDIATE")

        ambulances = [
            ("VR-001", "Driver A", "Mulago", 0.3382, 32.5764),
            ("VR-002", "Driver B", "Nakawa", 0.3325, 32.6150),
            ("VR-003", "Driver C", "Nsambya", 0.3010, 32.5900),
            ("VR-004", "Driver D", "Ntinda", 0.3600, 32.6100),
            ("VR-005", "Driver E", "Rubaga", 0.3020, 32.5520),
            ("VR-006", "Driver F", "Kawempe", 0.3850, 32.5600)
        ]

        conn.executemany("""
            INSERT OR IGNORE INTO ambulances
            (registration, driver_name, location,
             latitude, longitude)
            VALUES (?, ?, ?, ?, ?)
        """, ambulances)

        groups = [
            "A+", "A-", "B+", "B-",
            "AB+", "AB-", "O+", "O-"
        ]

        banks = {
            "Blood Bank A": [20, 5, 15, 4, 8, 2, 30, 6],
            "Blood Bank B": [15, 3, 10, 2, 5, 1, 20, 4],
            "Blood Bank C": [10, 2, 8, 1, 4, 1, 15, 3]
        }

        for bank, quantities in banks.items():

            for group, units in zip(groups, quantities):

                conn.execute("""
                    INSERT OR IGNORE INTO blood_inventory
                    (blood_bank, blood_group, units)
                    VALUES (?, ?, ?)
                """, (bank, group, units))

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
