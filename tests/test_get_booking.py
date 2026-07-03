from api.booking_api import BookingAPI
from utils.json_reader import read_json


def test_get_booking():

    booking = BookingAPI.create_booking()

    booking_id = booking["bookingid"]

    result = BookingAPI.get_booking(booking_id)

    print(result)

    expected_data = read_json("testdata/booking_data.json")

    assert result["firstname"] == expected_data["firstname"]
    assert result["lastname"] == expected_data["lastname"]
    assert result["totalprice"] == expected_data["totalprice"]