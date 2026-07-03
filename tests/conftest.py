import pytest
from api.auth_api import AuthAPI


@pytest.fixture(scope="session")
def token():
    return AuthAPI.get_token()