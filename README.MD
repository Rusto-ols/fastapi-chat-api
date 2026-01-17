

### REST API для управления чатами и сообщениями.

## 🚀 Запуск проекта

```bash
docker-compose up --build
```
Приложение будет доступно по адресу: http://localhost:8000

## 📚 Документация API
Swagger UI: http://localhost:8000/docs

ReDoc: http://localhost:8000/redoc

# 🔌 Эндпоинты
Создать чат
```
POST /chats/
Content-Type: application/json
{"title": "Название чата"}
```
Получить чат с сообщениями
```
GET /chats/{chat_id}?limit=20
```
limit — количество сообщений (по умолчанию 20, максимум 100)
Сообщения сортируются по дате создания (новые сверху)

Удалить чат
```
DELETE /chats/{chat_id}
```
Удаляет чат и все его сообщения (каскадное удаление)

# Запустить тесты
```bash
docker-compose exec app python simple_test.py
```
# 🛠 Технологии
+ Backend: Python 3.10, FastAPI, SQLAlchemy 2.0
+ Database: PostgreSQL 15
+ Migrations: Alembic
+ Containerization: Docker, Docker Compose
+ Testing: Pytest
``````
app/
├── api/           # FastAPI роуты
├── db/            # Подключение к БД, сессии
├── models/        # SQLAlchemy модели
├── schemas/       # Pydantic схемы
└── main.py        # Точка входа
alembic/           # Миграции базы данных
docker-compose.yml # Конфигурация Docker
``````

