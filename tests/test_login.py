import pytest
import allure
import requests


@allure.epic("Test API Login")
@allure.feature("Login")
class TestLogin:

    @allure.story("Successful login")
    @allure.title("Успешный логин с валидными данными")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_successful_login(self, base_url):
        """Игрок с правильными данными получает success=true"""
        response = requests.post(
            f"{base_url}/login",
            json={"username": "user1", "password": "pass123"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["username"] == "user1"
        assert "успешная" in data["message"].lower()

    @allure.story("Failed login")
    @allure.title("Логин с неверным паролем возвращает success=false")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_wrong_password(self, base_url):
        """Неверный пароль -> success=false"""
        response = requests.post(
            f"{base_url}/login",
            json={"username": "user1", "password": "wrong_password"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["success"] is False
        assert "неверное" in data["message"].lower()

    @allure.story("Validation")
    @allure.title("Логин с пустым именем возвращает 422")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_empty_username(self, base_url):
        """Пустое имя -> 422 Validation Error"""
        response = requests.post(
            f"{base_url}/login",
            json={"username": "", "password": "pass123"}
        )
        assert response.status_code == 422