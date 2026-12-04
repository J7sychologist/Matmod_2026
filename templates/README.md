# Шаблон оформления

`hw_template/` — минимальный пакет-шаблон: так оформляется каждое задание.

## Как использовать

1. Скопируйте папку в свою папку под номер задания:

   ```bash
   # Windows (PowerShell)
   Copy-Item templates/hw_template ivanov_petr/hw1 -Recurse
   # macOS / Linux
   cp -r templates/hw_template ivanov_petr/hw1
   ```

2. Расчёты пишите в `methods.py`, порядок запуска и вывод — в `__main__.py`.
3. Проверьте из корня репозитория:

   ```bash
   python -m ivanov_petr.hw1
   ```

## Структура пакета

    hw_template/
    ├── __init__.py   # папка — пакет
    ├── __main__.py   # порядок запуска и вывода результатов
    └── methods.py    # все функции с расчётами

Полный разобранный пример — пакет `hw0/` в корне репозитория.
