from database.db import init_db, get_connection

init_db()

ambulances = [
    ("VR-001", "Driver A", "Mulago", 0.3382, 32.5764),
    ("VR-002", "Driver B", "Nakawa", 0.3325, 32.6150),
    ("VR-003", "Driver C", "Nsambya", 0.3010, 32.5900),
    ("VR-004", "Driver D", "Ntinda", 0.3600, 32.6100),
    ("VR-005", "Driver E", "Rubaga", 0.3020, 32.5520),
    ("VR-006", "Driver F", "Kawempe", 0.3850, 32.5600)
]

conn = get_connection()

conn.executemany("""
    INSERT OR IGNORE INTO ambulances
    (registration, driver_name, location,
     latitude, longitude)
    VALUES (?, ?, ?, ?, ?)
""", ambulances)

conn.commit()
conn.close()

print("Database initialised successfully.")
print("Sample ambulances added successfully.")
