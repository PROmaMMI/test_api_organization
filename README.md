# Тестовое задание: Создание REST API приложения для справочника организаций

## Быстрый старт

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/PROmaMMI/test_api_organization.git
   cd test_api_organization
   ```

2. **Настройте переменные окружения:**
   - Создайте `.env` файл по примеру `.env.example`.
   - Укажите параметры подключения к базе данных.

3. **Сборка и запуск через Docker:**
   ```bash
   docker-compose up --build
   ```
   После запуска приложение будет доступно на `http://localhost:8000`.

4. **Заполнение данными:**
   - Выполните скрипт для заполнения бд тестовыми данными
     ```bash
     docker-compose exec web python seed.py
     ```

5. **Документация:**
   - Все методы описаны в документации
   - Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
   - Redoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---