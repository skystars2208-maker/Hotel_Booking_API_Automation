import requests

from api.base_api import BaseAPI
from utils.config import BASE_URL, HEADERS
from utils.json_reader import read_json
from utils.logger import get_logger

logger = get_logger()


class BookingAPI:

    @staticmethod
    def create_booking():

        payload = read_json("testdata/booking_data.json")

        logger.info("Creating Booking...")
        logger.info(f"Request Payload: {payload}")

        response = BaseAPI.post(
            f"{BASE_URL}/booking",
            headers=HEADERS,
            json=payload
        )

        logger.info(f"Status Code: {response.status_code}")
        logger.info(f"Response: {response.json()}")

        assert response.status_code == 200

        return response.json()

    @staticmethod
    def get_booking(booking_id):

        logger.info(f"Getting Booking ID: {booking_id}")

        response = BaseAPI.get(
            f"{BASE_URL}/booking/{booking_id}",
            headers=HEADERS
        )

        logger.info(f"Status Code: {response.status_code}")
        logger.info(f"Response: {response.json()}")

        assert response.status_code == 200

        return response.json()

    @staticmethod
    def update_booking(booking_id, token):

        payload = read_json("testdata/booking_data.json")

        payload["firstname"] = "Updated"
        payload["lastname"] = "User"

        headers = {
            "Content-Type": "application/json",
            "Cookie": f"token={token}"
        }

        logger.info(f"Updating Booking ID: {booking_id}")

        response = BaseAPI.put(
            f"{BASE_URL}/booking/{booking_id}",
            headers=headers,
            json=payload
        )

        logger.info(f"Status Code: {response.status_code}")
        logger.info(f"Response: {response.json()}")

        assert response.status_code == 200

        return response.json()

    @staticmethod
    def delete_booking(booking_id, token):

        headers = {
            "Cookie": f"token={token}"
        }

        logger.info(f"Deleting Booking ID: {booking_id}")

        response = BaseAPI.delete(
            f"{BASE_URL}/booking/{booking_id}",
            headers=headers
        )

        logger.info(f"Status Code: {response.status_code}")
        logger.info(f"Response: {response.text}")

        assert response.status_code == 201

        return response.text