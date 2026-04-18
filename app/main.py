#main.py - обеспечивает сборку приложения и инфраструктуру проекта

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes_auth import router as auth_router
from app.api.routes_chat import router as chat_router

from app.core.config import settings

from app.db.base import Base
from app.db.session import engine

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Создает соединение с базой данных"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    yield
    await engine.dispose()


def create_app() -> FastAPI:
    """Создание приложения FastAPI"""
    app = FastAPI(
        title=settings.app_name,
        description="Защищённый API для взаимодействия с большой языковой моделью",
        version="0.1.0",
        lifespan=lifespan
    )
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    #Подключение роутеров
    app.include_router(auth_router, prefix="/auth", tags=["auth"])
    app.include_router(chat_router, prefix="/chat", tags=["chat"])
    
    @app.get("/health", tags=["health"])
    async def health_check():
        """Проверка запуска сервера"""
        return {"status": "ok", "env": settings.env}
    
    return app

#Точка входа программы
app = create_app()