Учебный проект по дисциплине "Принципы разработки на языке Python"

"Построение защищённого API для работы с большой языковой моделью"

Приложение llm-p представляет собой серверное приложение на FastAPI, предоставляющее защищённый API для взаимодействия с большой языковой моделью (LLM) через сервис OpenRouter. 

В приложении реализованы аутентификацию и авторизацию пользователей с использованием JWT, хранение данных в базе SQLite, при этом ответственность разделена между слоями приложения (API, бизнес-логика, доступ к данным).

Для установки и запуска приложения выполните следующие действия:

1.	Установите uv: 

    pip install uv
  
2.	Инициализируйте проект:

    uv init 
  
3.	Создайте виртуальное окружение:

    uv venv
  
4.	Активируйте виртуальное окружение:

 Для ОС Linux:      source .venv/bin/activate 
 Для ОС Windows:    .venv\Scripts\activate.bat 

5. Установите зависимости проекта:

    uv pip install -r <(uv pip compile pyproject.toml)

Структура проекта
Архитектура с разделением ответственности: API → UseCases → Repositories → DB / Services

llm_p/
├── pyproject.toml                 # Зависимости проекта (uv)
├── README.md                      # Описание проекта и запуск
├── .env.example                   # Пример переменных окружения
│
├── app/
│   ├── init.py
│   ├── main.py                    # Точка входа FastAPI
│   │
│   ├── core/                      # Общие компоненты и инфраструктура
│   │   ├── init.py
│   │   ├── config.py              # Конфигурация приложения (env → Settings)
│   │   ├── security.py            # JWT, хеширование паролей
│   │   └── errors.py              # Доменные исключения
│   │
│   ├── db/                        # Слой работы с БД
│   │   ├── init.py
│   │   ├── base.py                # DeclarativeBase
│   │   ├── session.py             # Async engine и sessionmaker
│   │   └── models.py              # ORM-модели (User, ChatMessage)
│   │
│   ├── schemas/                   # Pydantic-схемы (вход/выход API)
│   │   ├── init.py
│   │   ├── auth.py                # Регистрация, логин, токены
│   │   ├── user.py                # Публичная модель пользователя
│   │   └── chat.py                # Запросы и ответы LLM
│   │
│   ├── repositories/              # Репозитории (ТОЛЬКО SQL/ORM)
│   │   ├── init.py
│   │   ├── users.py               # Доступ к таблице users
│   │   └── chat_messages.py       # Доступ к истории чатов
│   │
│   ├── services/                  # Внешние сервисы
│   │   ├── init.py
│   │   └── openrouter_client.py   # Клиент OpenRouter / LLM
│   │
│   ├── usecases/                  # Бизнес-логика приложения
│   │   ├── init.py
│   │   ├── auth.py                # Регистрация, логин, профиль
│   │   └── chat.py                # Логика общения с LLM
│   │
│   └── api/                       # HTTP-слой (тонкие эндпоинты)
│       ├── init.py
│       ├── deps.py                # Dependency Injection
│       ├── routes_auth.py         # /auth/*
│       └── routes_chat.py         # /chat/*
│
└── app.db                         # SQLite база (создаётся при запуске) 

Запуск приложения

uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 

Документация всех реализованных эндпоинтов и возможность их тестирования доступна по ссылке:

http://0.0.0.0:8000/docs

Пример работы приложения:

регистрация пользователя:


логин и получение JWT:


авторизация через Swagger:


вызов POST /chat:


получение истории через GET /chat/history:


удаление истории через DELETE /chat/history:
