import pytest
import allure
import requests


@allure.epic("Test API Shop")
@allure.feature("Shop")
class TestShop:

    @allure.story("Players list")
    @allure.title("Получение списка игроков")
    def test_get_players(self, base_url):
        """API возвращает список из 3 игроков"""
        response = requests.get(f"{base_url}/players")

        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 3
        assert data[0]["name"] == "player1"

    @allure.story("Balance")
    @allure.title("Получение баланса игрока")
    def test_get_balance_existing_user(self, base_url):
        """Баланс player1 = 1000"""
        response = requests.get(f"{base_url}/balance/player1")

        assert response.status_code == 200
        data = response.json()
        assert data["username"] == "player1"
        assert data["balance"] == 1000

    @allure.story("Balance")
    @allure.title("Получение баланса несуществующего игрока -> 404")
    def test_get_balance_nonexistent_user(self, base_url):
        """Несуществующий игрок -> 404"""
        response = requests.get(f"{base_url}/balance/unknown_player")

        assert response.status_code == 404

    @allure.story("Purchase")
    @allure.title("Успешная покупка зелья")
    def test_successful_purchase(self, base_url):
        """player1 покупает зелье за 50"""
        response = requests.post(
            f"{base_url}/purchase",
            json={"username": "player1", "item": "potion"}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["item"] == "Зелье"
        assert data["remaining_balance"] == 950

    @allure.story("Purchase")
    @allure.title("Покупка при недостатке средств -> 402")
    def test_purchase_not_enough_funds(self, base_url):
        """player2 (баланс 50) не может купить меч за 500"""
        response = requests.post(
            f"{base_url}/purchase",
            json={"username": "player2", "item": "sword"}
        )

        assert response.status_code == 402
        assert "Недостаточно средств" in response.json()["detail"]

    @allure.story("Connection error")
    @allure.title("Обработка ошибки соединения")
    def test_connection_error(self):
        """Тест корректно обрабатывает недоступность сервера"""
        wrong_url = "http://localhost:9999/status"

        with pytest.raises(requests.exceptions.ConnectionError):
            requests.get(wrong_url, timeout=2)