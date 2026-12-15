import pytest
import requests
import time
import os
from dotenv import load_dotenv

load_dotenv()

#URL API: либо из переменной окружения, либо локальный
BASE_URL = os.getenv("API_URL", "http://localhost:8000")

print(f"Используемый URL: {BASE_URL}\n")

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL

@pytest.fixture(scope="session", autouse=True)
def wake_up_service(base_url):
    """Ждём запуск Render"""
    try:
        for attempt in range(5):
            try:
                response = requests.get(f"{base_url}/status", timeout=60)
                if response.status_code == 200:
                    print(f"Render запущен, попыток: {attempt + 1}")
                    return
            except requests.exceptions.Timeout:
                print(f"{attempt + 1}: запускаем Render")
                time.sleep(5)
        pytest.skip("Сервис ещё не запущен")
    except requests.exceptions.ConnectionError:
        pytest.skip(f"Ошибка подключения к {base_url}")