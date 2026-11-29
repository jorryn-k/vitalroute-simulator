from services.ambulance import (
    add_ambulance,
    get_available_ambulances
)

from services.requests import (
    create_request,
    get_requests
)

from services.dispatch import (
    dispatch_next,
    get_dispatch_records,
    update_dispatch_status,
    calculate_distance
)


def add_test_ambulance():

    add_ambulance(
        "TEST-001",
        "Test Driver",
        "Mulago",
        0.3382,
        32.5764
    )


def add_test_request(priority="High"):

    return create_request(
        "Test Patient",
        "Wandegeya",
        0.3360,
        32.5700,
        "Road accident",
        priority
    )


def test_distance():

    distance = calculate_distance(
        0.3382, 32.5764,
        0.3382, 32.5764
    )

    assert distance == 0


def test_successful_dispatch():

    add_test_ambulance()
    add_test_request()

    dispatch_next()

    records = get_dispatch_records()

    assert len(records) == 1
    assert records[0]["status"] == "Assigned"


def test_priority_selection():

    add_test_ambulance()

    add_test_request("Low")
    add_test_request("Critical")

    dispatch_next()

    record = get_dispatch_records()[0]

    assert record["priority"] == "Critical"


def test_nearest_ambulance():

    add_test_ambulance()

    add_ambulance(
        "TEST-002",
        "Second Driver",
        "Nakawa",
        0.3325,
        32.6150
    )

    add_test_request()

    dispatch_next()

    record = get_dispatch_records()[0]

    assert record["registration"] == "TEST-001"


def test_no_available_ambulance():

    add_test_request()

    dispatch_next()

    assert len(get_dispatch_records()) == 0
    assert get_requests()[0]["status"] == "Pending"


def test_no_pending_request():

    add_test_ambulance()

    dispatch_next()

    assert len(get_dispatch_records()) == 0


def test_prevent_duplicate_dispatch():

    add_test_ambulance()
    add_test_request()

    dispatch_next()
    dispatch_next()

    assert len(get_dispatch_records()) == 1


def test_complete_dispatch():

    add_test_ambulance()
    add_test_request()

    dispatch_next()

    record = get_dispatch_records()[0]

    update_dispatch_status(
        record["id"],
        "In Transit"
    )

    update_dispatch_status(
        record["id"],
        "Completed"
    )

    assert get_requests()[0]["status"] == "Completed"

    assert len(get_available_ambulances()) == 1
