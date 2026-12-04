"""Повторный запрос при ошибке пользовательского ввода."""


def read_int(prompt):
    """Прочитать целое число; неверную запись предложить исправить."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: введите целое число, например 2 или -3.")


def read_text(prompt):
    """Прочитать непустую строку без пробелов по краям."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Ошибка: строка не должна быть пустой.")
