from services.blood import (
    allocate_blood,
    get_blood_allocations
)

print(allocate_blood())
print(allocate_blood())
print(allocate_blood())

print("\nALLOCATION RECORDS")

for record in get_blood_allocations():
    print(record)
