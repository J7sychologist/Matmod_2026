# Гайд по Git и GitHub

## 1. Установка Git

- **Windows**: установщик с [git-scm.com](https://git-scm.com) (настройки по умолчанию).
- **macOS**: `xcode-select --install` или `brew install git`.
- **Linux**: `sudo apt install git`.

Проверка:

    git --version

## 2. Первый запуск (один раз)

    git config --global user.name "Ivan Ivanov"
    git config --global user.email "you@example.com"

## 3. Забрать репозиторий (один раз)

    git clone https://github.com/J7sychologist/Matmod_2026.git
    cd Matmod_2026

## 4. Настроить окружение (один раз)

Windows: запустите `runner.bat` — он создаст `.venv` и установит зависимости.

macOS / Linux:

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## 5. Забрать новое задание

    git checkout main
    git pull

Условия заданий появляются в папке `homework/`.

## 6. Сдать задание (каждый раз)

    # 1) свежая ветка под задание (фамилия-номер)
    git checkout main
    git pull
    git checkout -b ivanov-hw1

    # 2) скопировать шаблон в свою папку (фамилия_имя — латиницей,
    #    через подчёркивание: это имя Python-пакета!)
    cp -r templates/hw_template ivanov_petr/hw1
    # Windows (PowerShell): Copy-Item templates/hw_template ivanov_petr/hw1 -Recurse

    # 3) написать решение и проверить
    python -m ivanov_petr.hw1

    # 4) отправить
    git add ivanov_petr
    git commit -m "HW1: интеграл dx/x"
    git push -u origin ivanov-hw1

    # 5) открыть Pull Request на GitHub: ivanov-hw1 -> main
    #    заголовок: "HW1 — Иванов Пётр"

## 7. Исправления после ревью

    git checkout ivanov-hw1
    # ...правки...
    git add .
    git commit -m "Правки по ревью"
    git push

PR обновится сам, новый создавать не нужно.

## Шпаргалка

| Команда | Что делает |
|---|---|
| `git status` | что изменилось |
| `git diff` | показать изменения |
| `git log --oneline` | последние коммиты |
| `git pull` | забрать обновления |
| `git checkout -b имя` | создать ветку |
