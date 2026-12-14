import pytest
import os

#URL API: либо из переменной окружения, либо локальный
BASE_URL = os.getenv("API_URL", "http://localhost:8000")


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL