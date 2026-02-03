# Guide API

REST API для справочника организаций, зданий и операций. Позволяет управлять организациями, их адресами (зданиями с геоданными) и иерархией операций, а также искать объекты по координатам.

---

## Содержание

- [Технологический стек](#технологический-стек)
- [Требования](#требования)
- [Установка и запуск](#установка-и-запуск)
- [Конфигурация](#конфигурация)
- [Структура проекта](#структура-проекта)
- [API](#api)
- [Миграции БД](#миграции-бд)
- [Тестирование](#тестирование)
- [Разработка без Docker](#разработка-без-docker)

---

## Технологический стек

| Роль | Технологии |
|------|------------|
| **Backend** | Python 3.12, FastAPI, SQLAlchemy 2, Pydantic, geoalchemy2, dependency-injector |
| **База данных** | PostgreSQL 17 + PostGIS (геоданные) |
| **Миграции** | Alembic |
| **DevOps** | Docker, Docker Compose, Uvicorn |

---

## Требования

- **Docker** и **Docker Compose** — для запуска в контейнерах  
  или  
- **Python 3.12+**, **PostgreSQL 17** с расширением **PostGIS** — для локального запуска

---

## Установка и запуск

### Запуск через Docker Compose (рекомендуется)

1. Клонируйте репозиторий и перейдите в каталог проекта:
   ```bash
   cd TestAPI
   ```

2. Создайте в корне проекта файл `.env` и задайте переменные из раздела [Конфигурация](#конфигурация).

3. Запустите сервисы:
   ```bash
   docker compose up --build
   ```

   При первом запуске будут выполнены:
   - Поднятие БД;
   - Сборка образа приложения;
   - Миграции Alembic (`alembic upgrade head`);
   - Заполнение БД тестовыми данными (`python scripts/seed_db.py`);
   - Запуск API на порту из `PROJECT_PORT`.

4. API будет доступно по адресу:
   - **Приложение:** `http://localhost:<PROJECT_PORT>` (по умолчанию `8000`)
   - **Документация Swagger:** `http://localhost:8000/api/docs`
   - **ReDoc:** `http://localhost:8000/api/redoc`
   - **Health-check:** `http://localhost:8000/health`

_Важно учесть, что при повторных запусках данные будут заполняться повторно_
---

## Конфигурация

Переменные окружения (файл `.env` или переменные окружения):

| Переменная | Описание | Пример |
|------------|----------|--------|
| `DATABASE_NAME` | Имя БД PostgreSQL | `guide` |
| `DATABASE_ADDRESS` | Хост БД (в Docker — имя сервиса `db`) | `db` или `127.0.0.1` |
| `DATABASE_USER` | Пользователь БД | `postgres` |
| `DATABASE_PASSWORD` | Пароль БД | — |
| `PROJECT_HOST` | Хост приложения (в Docker — `0.0.0.0` для доступа извне) | `0.0.0.0` или `127.0.0.1` |
| `PROJECT_PORT` | Порт приложения | `8000` |
| `API_KEY` | Статический ключ для авторизации (Bearer) | — |
| `DEBUG` | Режим отладки (в данный момент не влияет) | `true` / `false` |
| `CORS_ORIGINS` | Разрешённые CORS-адреса | `["*"]` |
| `CORS_HEADERS` | Разрешённые CORS-заголовки | `["*"]` |
| `MAX_OPERATION_LEVEL` | Максимальный уровень вложенности операций (0–2) | `3` |

**Важно:** `CORS_ORIGINS` и `API_KEY` являются чувствительными данными и нужно осознавать их важность в безопасности.

---

## Структура проекта

```
TestAPI/
├── app/
│   ├── main.py              # Точка входа, подключение роутеров и обработчиков ошибок
│   ├── api/                 # Роутеры и middleware
│   │   ├── v1/              # Эндпоинты API v1: buildings, operations, organizations
│   │   ├── context_middleware.py # Middleware для управления транзакциями
│   │   └── extension_handlers.py # Глобальные обработчики ошибок
│   ├── core/                # Конфиг, UoW, OpenAPI-метаданные
│   ├── containers/          # DI-контейнер (dependency-injector)
│   ├── dependencies/        # Зависимости FastAPI (auth)
│   ├── objects/             # Схемы, доменные модели, DTO, исключения
│   ├── repositories/        # Репозитории доступа к БД
│   └── services/            # Бизнес-логика
├── alembic/                 # Миграции БД
│   ├── env.py
│   └── versions/
├── scripts/
│   └── seed_db.py           # Начальное заполнение БД (здания, операции, организации)
├── tests/
│   ├── conftest.py          # Фикстуры (TestClient, подмена auth)
│   └── test_api.py          # Тесты API
├── docker-compose.yml       # Сервисы db + app
├── Dockerfile
├── requirements.txt
├── alembic.ini
├── pytest.ini
└── log.ini
```

---

## API

Базовый префикс: **`/api/v1`**.

Все запросы требуют заголовка авторизации:

```http
Authorization: Bearer <API_KEY>
```

### Эндпоинты

- **Health:**  
  `GET /health` — проверка работы сервиса.

- **Здания (Buildings):**
  - `POST /api/v1/buildings` — создание здания (адрес + координаты `[lon, lat]`).
  - `GET /api/v1/buildings/{id}` — получение здания по ID.
  - `PUT /api/v1/buildings/{id}` — обновление здания.
  - `DELETE /api/v1/buildings/{id}` — удаление здания.
  - `GET /api/v1/buildings/near?coordinates=...&radius=...` — здания в радиусе (м).
  - `GET /api/v1/buildings/near/organizations?coordinates=...&radius=...` — организации в зданиях рядом с точкой.

- **Операции (Operations):**
  - `POST /api/v1/operations` — создание операции (имя, `parent_id` для иерархии).
  - `GET /api/v1/operations/{id}` — получение операции.
  - `PUT /api/v1/operations/{id}` — обновление операции.
  - `DELETE /api/v1/operations/{id}` — удаление операции.
  - `GET /api/v1/operations/{id}/organizations` — организации, связанные с данной операцией (включая дочерние).

- **Организации (Organizations):**
  - `POST /api/v1/organizations` — создание организации (имя, телефоны, `building_id`, `operation_ids`).
  - `GET /api/v1/organizations` — список с фильтрами `building_id`, `name`.
  - `GET /api/v1/organizations/{id}` — организация по ID.
  - `PUT /api/v1/organizations/{id}` — обновление организации.
  - `DELETE /api/v1/organizations/{id}` — удаление организации.

Полное описание запросов/ответов и кодов ошибок — в **Swagger** (`/api/docs`) и **ReDoc** (`/api/redoc`).

---

## Миграции БД

- Миграции: **Alembic** + **GeoAlchemy2** (таблицы `buildings` с полем `coordinates` типа geography).
- В Docker при старте контейнера `app` выполняется `alembic upgrade head`.

Локально:

```bash
# Применить все миграции
alembic upgrade head

# Откатить последнюю
alembic downgrade -1

# Новая ревизия (после изменения моделей)
alembic revision --autogenerate -m "описание"
```

Убедитесь, что в `.env` заданы `DATABASE_...` для хоста, где запущена БД PostgreSQL.

---

## Тестирование

- Фреймворк: **pytest**.
- В тестах авторизация подменяется фикстурой (`conftest.py`), реальный `API_KEY` не нужен.
- Тесты ожидают доступное API (по умолчанию через `TestClient` к тому же приложению).

Запуск тестов:

```bash
# Все тесты
pytest

# С выводом
pytest -v

# Конкретный файл
pytest tests/test_api.py -v
```

Перед запуском тестов должна быть применена схема БД (`alembic upgrade head`). Если тесты обращаются к реальной БД, поднимите её.

---

## Разработка без Docker

1. Установите Python 3.12+, создайте виртуальное окружение и установите зависимости:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate # Windows
   pip install -r requirements.txt
   ```

2. Поднимите PostgreSQL 17 с PostGIS, создайте БД и пользователя по значениям из `.env`.

3. Примените миграции и при необходимости заполните БД:
   ```bash
   alembic upgrade head
   python scripts/seed_db.py
   ```

4. Запустите приложение:
   ```bash
   python -m app.main
   ```
   Или через uvicorn:
   ```bash
   uvicorn app.main:app --host 127.0.0.1 --port 8000
   ```

В `.env` для локального запуска укажите `DATABASE_ADDRESS=127.0.0.1` (или хост вашей БД).