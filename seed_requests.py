from database.db import init_db
from services.requests import create_request

init_db()

requests = [
    ("Patient A", "Wandegeya", 0.3360, 32.5700,
     "Road accident", "Critical"),

    ("Patient B", "Bukoto", 0.3540, 32.6000,
     "Medical emergency", "High"),

    ("Patient C", "Kabalagala", 0.2990, 32.6030,
     "Injury", "Medium")
]

for request in requests:
    request_id = create_request(*request)
    print(f"Request {request_id} created successfully.")
