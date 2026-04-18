#auth.py файл описывает Pydantic-схемы для регистрации и токенов.

from pydantic import BaseModel, EmailStr, Field

class RegisterRequest(BaseModel):
    email: EmailStr = Field(..., description="Email пользователя", example="student_surname@mail.com")
    password: str = Field(..., min_length=8, max_length=64, description="Пароль пользователя")

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"