#errors.py в файле нужно описаны собственные исключения приложения, которыми пользуются usecase и сервисы.
class AppError(Exception):
    """Базовая ошибка приложения"""
    pass

class ConflictError(AppError):
    """Конфликт (объект уже существует)"""
    pass

class UnauthorizedError(AppError):
    """Ошибка авторизации"""
    pass

class ForbiddenError(AppError):
    """Недостаточно прав"""
    pass


class NotFoundError(AppError):
    """Не найдено (объект отсутствует в базе)"""
    pass


class ExternalServiceError(AppError):
    """Ошибка внешнего сервиса"""
    pass
