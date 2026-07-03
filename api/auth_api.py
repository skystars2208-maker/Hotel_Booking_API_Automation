import requests
from utils.config import BASE_URL, USERNAME, PASSWORD, HEADERS


class AuthAPI:

    @staticmethod
    def get_token():

        payload = {
            "username": USERNAME,
            "password": PASSWORD
        }

        response = requests.post(
            f"{BASE_URL}/auth",
            headers=HEADERS,
            json=payload
        )

        assert response.status_code == 200

        return response.json()["token"]