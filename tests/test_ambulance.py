from services.ambulance import (
    add_ambulance,
    get_ambulances,
    get_available_ambulances,
    update_ambulance_status
)


def test_register_ambulance():

    add_ambulance(
        "TEST-001",
        "Test Driver",
        "Mulago",
        0.3382,
        32.5764
    )

    records = get_ambulances()

    assert len(records) == 1
    assert records[0]["registration"] == "TEST-001"


def test_default_availability():

    add_ambulance(
        "TEST-001",
        "Test Driver",
        "Mulago",
        0.3382,
        32.5764
    )

    records = get_available_ambulances()

    assert len(records) == 1
    assert records[0]["status"] == "Available"


def test_unavailable_ambulance():

    add_ambulance(
        "TEST-001",
        "Test Driver",
        "Mulago",
        0.3382,
        32.5764
    )

    ambulance = get_ambulances()[0]

    update_ambulance_status(
        ambulance["id"],
        "Unavailable"
    )

    assert len(get_available_ambulances()) == 0
