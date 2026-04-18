#security.py файл реализует криптографию и безопасность на уровне “утилит”

from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from typing import Optional

from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    """Функция хеширования пароля"""
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Функция проверки пароля"""
    return pwd_context.verify(plain_password, hashed_password)

def create_access_token(
    subject: int,
    role: str = "user",
    expires_delta: Optional[timedelta] = None
) -> str:
    """Генерация токена доступа"""
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(
            minutes=settings.access_token_expire_minutes
        )
    
    to_encode = {
        "sub": str(subject),
        "role": role,
        "exp": expire,
        "iat": datetime.utcnow()
    }
    
    encoded_jwt = jwt.encode(
        to_encode,
        settings.jwt_secret,
        algorithm=settings.jwt_alg
    )
    
    return encoded_jwt

def decode_access_token(token: str) -> Optional[dict]:
    """Функция декодирования токена"""
    try:
        payload = jwt.decode(
            token,
            settings.jwt_secret,
            algorithms=[settings.jwt_alg]
        )
        return payload
    except JWTError:
        return None