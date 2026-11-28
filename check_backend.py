from services.ambulance import get_ambulances
from services.requests import get_requests
from services.dispatch import get_dispatch_records

print("\nAMBULANCES")

for ambulance in get_ambulances():
    print(
        ambulance["registration"],
        ambulance["location"],
        ambulance["status"]
    )

print("\nEMERGENCY REQUESTS")
print(get_requests())

print("\nDISPATCH RECORDS")
print(get_dispatch_records())
