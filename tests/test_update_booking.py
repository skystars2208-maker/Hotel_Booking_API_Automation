from api.booking_api import BookingAPI


def test_update_booking(token):

    booking = BookingAPI.create_booking()

    booking_id = booking["bookingid"]

    updated = BookingAPI.update_booking(
        booking_id,
        token
    )

    print(updated)

    assert updated["firstname"] == "Updated"
    assert updated["lastname"] == "User"