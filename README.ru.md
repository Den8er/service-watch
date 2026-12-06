# Состояние сервиса

[English](README.md) · [Русский](README.ru.md) · [Открыть демо](https://den8er.github.io/service-watch/?lang=ru)

От первого сбоя до восстановления сервиса оплаты. Монитор сохраняет историю проверок и инцидентов в SQLite.

[![Состояние сервиса](docs/preview-ru.png)](https://den8er.github.io/service-watch/?lang=ru)

## Воспроизвести инцидент

Из корня репозитория, Python 3.11. Создайте окружение командой `python -m venv .venv`. Активация в PowerShell — `.\.venv\Scripts\Activate.ps1`, в macOS/Linux — `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python demo.py
python -m pytest -q
```

Для живой проверки запустите `docker compose up -d`, затем `docker compose stop target`. Через два опроса выполните `docker compose start target`. Журнал доступен через `docker compose logs monitor`, остановка — `docker compose down`. Без Docker запустите `python watch.py http://127.0.0.1:8000` со своим HTTP-сервером. Для одной цели и БД используйте один монитор.

## Как устроен проект

`watch.py` проверяет HTTP каждые пять секунд. Два сбоя подряд открывают инцидент с момента первого сбоя. Следующий успех закрывает его. Проверка и изменение инцидента сохраняются одной транзакцией SQLite. `demo.py` воспроизводит фиксированную последовательность, показанную в веб-демо.

В папке `docs/` находится статическая демонстрация на примерах. Для обработки собственных данных используйте Python-команду выше.

Denis Matskov · Специалист по Data Science и AI-тренер · [Портфолио](https://den8er.github.io/Den8er/?lang=ru)
