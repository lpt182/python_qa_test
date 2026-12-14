# Python+pytest QA test

Небольшой проект на python+pytest

## Локальный запуск

### 1. Запустить backend локально

cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

### 2. Тесты

# Установить зависимости для тестов
pip install -r requirements.txt

# Запустить тесты
pytest

# Allure
pytest --alluredir=allure-results

# Посмотреть отчёт
allure serve allure-results