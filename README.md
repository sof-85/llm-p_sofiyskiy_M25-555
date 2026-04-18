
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
<img width="1031" height="515" alt="Регистрация" src="https://github.com/user-attachments/assets/8fe04bfa-f162-453a-aaea-d7f9fddda11f" />

логин и получение JWT:
<img width="1020" height="485" alt="Получение токена" src="https://github.com/user-attachments/assets/6b943f5b-65db-4978-9f96-82e9e4402f42" />

авторизация через Swagger:
<img width="454" height="340" alt="Авторизация" src="https://github.com/user-attachments/assets/945366df-1958-4a3e-b005-b69606c298b4" />


вызов POST /chat:
<img width="882" height="579" alt="Чат1" src="https://github.com/user-attachments/assets/ee91ef54-2ee1-4a9b-a586-6f2c0335d174" />

<img width="879" height="579" alt="Чат2" src="https://github.com/user-attachments/assets/b99389d1-e923-44d5-ab21-a54fcd8bdc39" />

получение истории через GET /chat/history:
<img width="873" height="555" alt="Просмотр истории" src="https://github.com/user-attachments/assets/bb8b3cb9-14bb-4606-8425-69dfe785227d" />

удаление истории через DELETE /chat/history:
<img width="903" height="357" alt="Удаление истории" src="https://github.com/user-attachments/assets/1b89501e-44aa-4dd6-936c-ac1eeefaf189" />
