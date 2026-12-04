"""1.4. Проверка запущенного Python; установка ПО этим файлом не выполняется."""

import importlib.util
import platform


def main():
    print("Система, в которой запущена проверка:", platform.system())
    print("Python:", platform.python_version())
    for name in ("IPython", "ipykernel", "notebook"):
        available = importlib.util.find_spec(name) is not None
        print(f"{name}: {'доступен' if available else 'не установлен в этой среде'}")
    print("Проверка не подтверждает установку Anaconda на другом компьютере.")


if __name__ == "__main__":
    main()
