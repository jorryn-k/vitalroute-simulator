from database.db import get_connection

from services.blood import (
    create_blood_request,
    get_blood_inventory,
    get_blood_requests,
    get_blood_allocations,
    allocate_blood,
    restock_blood,
    complete_blood_request
)


def add_inventory(units=10):

    conn = get_connection()

    conn.execute("""
        INSERT INTO blood_inventory
        (blood_bank, blood_group, units)
        VALUES (?, ?, ?)
    """, ("Test Bank", "O+", units))

    conn.commit()
    conn.close()


def test_successful_allocation():

    add_inventory()

    create_blood_request(
        "Test Hospital", "O+", 5, "High"
    )

    allocate_blood()

    assert len(get_blood_allocations()) == 1

    assert get_blood_requests()[0]["status"] == "Allocated"


def test_inventory_deduction():

    add_inventory(10)

    create_blood_request(
        "Test Hospital", "O+", 4, "High"
    )

    allocate_blood()

    assert get_blood_inventory()[0]["units"] == 6


def test_insufficient_stock():

    add_inventory(2)

    create_blood_request(
        "Test Hospital", "O+", 5, "Critical"
    )

    allocate_blood()

    assert len(get_blood_allocations()) == 0

    assert get_blood_requests()[0]["status"] == "Pending"

    assert get_blood_inventory()[0]["units"] == 2


def test_unavailable_blood_group():

    add_inventory()

    create_blood_request(
        "Test Hospital", "AB-", 3, "High"
    )

    allocate_blood()

    assert len(get_blood_allocations()) == 0


def test_restock():

    add_inventory(2)

    inventory = get_blood_inventory()[0]

    restock_blood(inventory["id"], 8)

    assert get_blood_inventory()[0]["units"] == 10


def test_complete_blood_request():

    add_inventory()

    request_id = create_blood_request(
        "Test Hospital", "O+", 3, "High"
    )

    allocate_blood()

    complete_blood_request(request_id)

    assert get_blood_requests()[0]["status"] == "Completed"


def test_prevent_duplicate_allocation():

    add_inventory()

    create_blood_request(
        "Test Hospital", "O+", 3, "High"
    )

    allocate_blood()
    allocate_blood()

    assert len(get_blood_allocations()) == 1

    assert get_blood_inventory()[0]["units"] == 7
