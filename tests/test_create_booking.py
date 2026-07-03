from api.booking_api import BookingAPI
from utils.json_reader import read_json


def test_create_booking():

    booking = BookingAPI.create_booking()

    print(booking)

    expected_data = read_json("testdata/booking_data.json")

    assert "bookingid" in booking
    assert booking["booking"]["firstname"] == expected_data["firstname"]
    assert booking["booking"]["lastname"] == expected_data["lastname"]
    assert booking["booking"]["totalprice"] == expected_data["totalprice"]