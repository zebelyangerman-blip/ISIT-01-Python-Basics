"""1.5. Приветствие и произведение двух чисел с наименованием предмета."""

from input_helpers import read_int, read_text


def greeting(a):
    """Сформировать приветствие с пробелом после Hello."""
    return "Hello " + a


def product_with_word(n, m, word):
    """Перемножить целые числа, преобразовать результат в строку."""
    return str(n * m) + " " + word.strip()


def main():
    try:
        a = read_text("Введите имя: ")
        print(greeting(a))
        n = read_int("Первое целое число: ")
        m = read_int("Второе целое число: ")
        word = read_text("Наименование предмета: ")
        print(product_with_word(n, m, word))
    except (EOFError, KeyboardInterrupt):
        print("\nВвод прерван. Запустите программу ещё раз для ввода данных.")


if __name__ == "__main__":
    main()
