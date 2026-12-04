"""1.7. Возведение произвольного целого числа в целую степень."""

from input_helpers import read_int


def power(n, m):
    """Вычислить n ** m; ноль в отрицательной степени не определён."""
    if n == 0 and m < 0:
        raise ValueError("Нельзя возводить ноль в отрицательную степень.")
    return n ** m


def main():
    try:
        n = read_int("Основание n (целое): ")
        m = read_int("Показатель m (целое): ")
        print(power(n, m))
    except ValueError as error:
        print("Ошибка:", error)
    except OverflowError:
        print("Ошибка: результат не представим числом float при этой отрицательной степени.")
    except (EOFError, KeyboardInterrupt):
        print("\nВвод прерван. Запустите программу ещё раз для ввода данных.")


if __name__ == "__main__":
    main()
