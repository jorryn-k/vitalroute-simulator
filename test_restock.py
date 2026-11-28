from services.blood import (
    get_blood_inventory,
    restock_blood,
    allocate_blood
)

for stock in get_blood_inventory():
    if (
        stock["blood_bank"] == "Blood Bank A"
        and stock["blood_group"] == "AB-"
    ):
        restock_blood(stock["id"], 10)
        break

print(allocate_blood())
