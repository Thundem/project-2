# TechStore / Swag Labs: UI-фреймворк автоматизації

Python + Selenium WebDriver + Pytest + Allure, патерн Page Object.
Об'єкт тестування: https://www.saucedemo.com

## Структура

```
final_project/
├── pages/      # Page Objects (BasePage, LoginPage, InventoryPage, CartPage, CheckoutPage)
├── tests/      # Тестові сценарії (без локаторів)
├── utils/      # Конфігурація та генератор тестових даних
├── reports/    # Результати Allure (у .gitignore)
├── conftest.py # Фікстури: драйвер, вхід у систему, скриншот при помилці
├── requirements.txt
└── pytest.ini
```

## Встановлення залежностей

```bash
python -m venv venv
venv\Scripts\activate        # Windows (Linux/macOS: source venv/bin/activate)
pip install -r requirements.txt
```

Потрібен Google Chrome (драйвер завантажується автоматично Selenium Manager).

## Запуск тестів

```bash
pytest                       # за замовчуванням headless
HEADLESS=0 pytest            # з видимим браузером (Windows PowerShell: $env:HEADLESS=0; pytest)
pytest -m e2e                # лише наскрізний тест покупки
```

Результати зберігаються в `reports/allure-results`.

## Перегляд звіту Allure

Потрібен встановлений Allure Commandline (https://allurereport.org/docs/install/) і Java.

```bash
allure serve reports/allure-results
```

## Перевірка стилю

```bash
flake8
```

## Запуск у Docker

```bash
docker build -t techstore-tests .
docker run --rm -v "$(pwd)/reports:/app/reports" techstore-tests
allure serve reports/allure-results
```

## Jenkins

Файл `Jenkinsfile` описує етапи Checkout, Install, flake8, Run UI Tests та публікацію звіту Allure.
Замініть адресу репозиторію на власну.
