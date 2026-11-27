# LMS Project - Платформа для онлайн-обучения

Веб-приложение для управления онлайн-курсами, созданное на фреймворке Django. Проект включает в себя каталог курсов, систему авторизации и интеграцию с платежным шлюзом ЮKassa.

## Технологии
*   **Backend:** Python 3.13, Django 6.1.3
*   **База данных:** SQLite
*   **Frontend:** HTML5, CSS3, Bootstrap 5
*   **Платежи:** ЮKassa API (тестовый режим)

## Как запустить проект локально

1.  **Клонируйте репозиторий:**
    ```bash
    git clone https://github.com/ArutyunyanArmen26/lms_project.git
    cd lms_project
    ```

2.  **Создайте и активируйте виртуальное окружение (рекомендуется):**
    ```bash
    python -m venv venv
    # Для Windows:
    venv\Scripts\activate
    # Для Mac/Linux:
    source venv/bin/activate
    ```

3.  **Установите зависимости:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Выполните миграции базы данных:**
    ```bash
    python manage.py migrate
    ```

5.  **Создайте суперпользователя (для доступа в админку):**
    ```bash
    python manage.py createsuperuser
    ```

6.  **Запустите сервер:**
    ```bash
    python manage.py runserver
    ```

7.  Перейдите в браузере по адресу: `http://127.0.0.1:8000/`

##  Тестирование оплаты
Проект использует тестовый магазин ЮKassa. Для проверки оплаты используйте тестовую карту:
*   **Номер карты:** `5555 5555 5555 4477`
*   **Срок действия:** `12/30`
*   **CVV:** `123`

*(Настройки API ключей находятся в файле `settings.py`)*