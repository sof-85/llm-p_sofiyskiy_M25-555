#config.py - реализует конфигурацию приложения через pydantic-settings
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    app_name: str = "llm-p"
    env: str = "local"
    
    jwt_secret: str
    jwt_alg: str = "HS256"
    access_token_expire_minutes: int = 120
    
    sqlite_path: str = "./app.db"
    
    openrouter_api_key: str
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    openrouter_model: str = "stepfun/step-3.5-flash:free"
    openrouter_site_url: str = "https://example.com"
    openrouter_app_name: str = "llm-fastapi-openrouter"
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()