from services.dispatch import (
    dispatch_next,
    get_dispatch_records
)

print(dispatch_next())
print(dispatch_next())
print(dispatch_next())
print(dispatch_next())

for record in get_dispatch_records():
    print(record)
