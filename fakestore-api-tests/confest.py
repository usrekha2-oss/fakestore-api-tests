import pytest
from utils.api_client import APIClient

BASE_URL = "https://fakestoreapi.com"

@pytest.fixture(scope="session")
def api():
    return APIClient(BASE_URL)