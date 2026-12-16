from decorator import status_decorator


@status_decorator
def is_even(number: int) -> bool:
    return number % 2 == 0


@status_decorator
def check_password(password: str) -> bool:
    return len(password) >= 8


if __name__ == "__main__":
    print(is_even(4))              # Успіх
    print(is_even(7))              # Помилка
    print(check_password("12345"))  # Помилка
    print(check_password("qwerty12")) # Успіх
