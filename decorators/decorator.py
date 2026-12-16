from functools import wraps


def status_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if result is True:
            return "Успіх"
        return "Помилка"
    return wrapper
