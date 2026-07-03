from api.base_api import BaseAPI
from utils.config import BASE_URL
from utils.json_reader import read_json


def test_get_invalid_booking():

    response = BaseAPI.get(
        f"{BASE_URL}/booking/99999999"
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 404


def test_update_without_token():

    booking = BaseAPI.post(
        f"{BASE_URL}/booking",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json"
        },
        json=read_json("testdata/booking_data.json")
    ).json()

    booking_id = booking["bookingid"]

    payload = read_json("testdata/booking_data.json")
    payload["firstname"] = "Unauthorized"

    response = BaseAPI.put(
        f"{BASE_URL}/booking/{booking_id}",
        headers={
            "Content-Type": "application/json"
        },
        json=payload
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 403


def test_delete_without_token():

    booking = BaseAPI.post(
        f"{BASE_URL}/booking",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json"
        },
        json=read_json("testdata/booking_data.json")
    ).json()

    booking_id = booking["bookingid"]

    response = BaseAPI.delete(
        f"{BASE_URL}/booking/{booking_id}"
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 403


def test_invalid_login():

    payload = {
        "username": "wronguser",
        "password": "wrongpass"
    }

    response = BaseAPI.post(
        f"{BASE_URL}/auth",
        headers={
            "Content-Type": "application/json"
        },
        json=payload
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code == 200
    assert "reason" in response.json()


def test_create_booking_invalid_payload():

    payload = {
        "firstname": "",
        "lastname": "",
        "totalprice": "abc",
        "depositpaid": "yes"
    }

    response = BaseAPI.post(
        f"{BASE_URL}/booking",
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json"
        },
        json=payload
    )

    print(response.status_code)
    print(response.text)

    assert response.status_code in [400, 500]