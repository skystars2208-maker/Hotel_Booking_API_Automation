import requests

from api.booking_api import BookingAPI
from utils.config import BASE_URL


def test_delete_booking(token):

    booking = BookingAPI.create_booking()

    booking_id = booking["bookingid"]

    BookingAPI.delete_booking(booking_id, token)

    response = requests.get(f"{BASE_URL}/booking/{booking_id}")

    assert response.status_code == 404