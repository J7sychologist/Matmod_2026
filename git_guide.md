# Шпаргалка по Git и GitHub

## 1. Установка

### Git

- **Windows:** скачать с <https://git-scm.com/download/win> и установить
  (все настройки по умолчанию). Вместе с ним поставится Git Bash.
- **macOS:** `brew install git` (или само предложит при первом запуске).
- **Linux (Ubuntu/Debian):** `sudo apt install git`.

Проверка: `git --version`.

### Первая настройка (один раз после установки)

```bash
git config --global user.name "Ivan Petrov"
git config --global user.email "ваш_email@example.com"
```

Email укажите тот же, что привязан к аккаунту GitHub.

### GitHub

Зарегистрируйтесь на <https://github.com>. Приглашение в репозиторий курса
придёт на почту — примите его, иначе push не заработает.

## 2. Получение репозитория

```bash
git clone https://github.com/J7sychologist/Matmod_2026.git
cd Matmod_2026
```

Перед началом работы над каждым заданием обновляйте копию:

```bash
git pull
```

## 3. Сдача задания (кратко)

```bash
git pull                                  # 1. свежие условия
git checkout -b ivanov-hw1                # 2. своя ветка
# 3. скопировать homework/hw1 -> ivanov_petr/hw1 и заполнить TODO
python -m ivanov_petr.hw1                 # 4. проверка (из корня репозитория!)
git add ivanov_petr                       # 5. добавляем только свою папку
git commit -m "HW1 — Иванов Пётр"
git push -u origin ivanov-hw1             # 6. отправляем ветку
```

После push откройте **Pull Request** на сайте GitHub: ветка `ivanov-hw1`
в ветку `main`, заголовок `HW1 — Иванов Пётр`.

## 4. Полезные команды

| Команда | Что делает |
|---|---|
| `git status` | показать, что изменилось |
| `git pull` | забрать обновления курса |
| `git checkout -b имя` | создать ветку и перейти в неё |
| `git add папка` | подготовить изменения к коммиту |
| `git commit -m "текст"` | зафиксировать изменения |
| `git push` | отправить коммиты на GitHub |

## 5. Частые проблемы

- **push отклонён** — сначала `git pull`, затем снова `git push`.
- **Python не видит пакет** — запускайте `python -m ...` из корня репозитория.
- **Нет прав на push** — проверьте, что приняли приглашение коллаборатора (почта).
- **Windows: `python` не найден** — попробуйте `py -m ivanov_petr.hw1`.
