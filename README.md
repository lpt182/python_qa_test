# Python+pytest QA test

Небольшой проект на python+pytest

![Tests](https://github.com/lpt182/python_qa_test/actions/workflows/test-and-report.yml/badge.svg)
[![Allure Report](https://img.shields.io/badge/Allure_Report-live-blue)](https://lpt182.github.io/python_qa_test/)

## Запуск с backend на Render запуск

### API_URL

Переменная API_URL в .env не должна быть пустой, указать https://python-qa-test.onrender.com

### 2. Тесты

# Установить зависимости для тестов
pip install -r requirements.txt

# Запустить тесты
pytest

# Allure
pytest --alluredir=allure-results

# Посмотреть отчёт
allure serve allure-results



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