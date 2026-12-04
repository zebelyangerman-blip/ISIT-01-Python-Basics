"""1.6. Код из условия; разбор ключевых слов, имён и литералов в notebook."""


def main():
    try:
        # Эти три строки повторяют программу на изображении преподавателя.
        a = int(5)
        b = str(input())
        print(str(a) + b)
    except (EOFError, KeyboardInterrupt):
        print("\nВвод прерван.")


if __name__ == "__main__":
    main()
