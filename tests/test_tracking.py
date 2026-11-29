from services.requests import create_request

from services.blood import create_blood_request

from services.tracking import (
    create_tracking_code,
    track_request
)


def test_ambulance_tracking():

    request_id = create_request(
        "Test Patient",
        "Mulago",
        0.3382,
        32.5764,
        "Injury",
        "High"
    )

    token = create_tracking_code(
        "Ambulance", request_id
    )

    result = track_request(token)

    assert result["status"] == "Pending"
    assert result["request_type"] == "Ambulance"


def test_blood_tracking():

    request_id = create_blood_request(
        "Test Hospital", "O+", 2, "High"
    )

    token = create_tracking_code(
        "Blood", request_id
    )

    result = track_request(token)

    assert result["blood_group"] == "O+"
    assert result["request_type"] == "Blood"


def test_invalid_tracking_code():

    assert track_request("INVALID-CODE") is None


def test_patient_privacy():

    request_id = create_request(
        "Private Patient",
        "Mulago",
        0.3382,
        32.5764,
        "Injury",
        "High"
    )

    token = create_tracking_code(
        "Ambulance", request_id
    )

    result = track_request(token)

    assert "patient_name" not in result


def test_unique_tracking_codes():

    first = create_blood_request(
        "Hospital A", "O+", 2, "High"
    )

    second = create_blood_request(
        "Hospital B", "A+", 2, "High"
    )

    token1 = create_tracking_code("Blood", first)
    token2 = create_tracking_code("Blood", second)

    assert token1 != token2
