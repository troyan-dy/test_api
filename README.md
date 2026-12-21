# test_api

Учебный FastAPI-сервис со случайной задержкой ответа для задачи на асинхронные / конкурентные HTTP-запросы.

## Задача

Написать функцию `my_func`, которая принимает целое число `number`, выполняет GET-запросы к `test_api` в диапазоне `/test_api/{number}` — `/test_api/{number + 50}` (включительно) и возвращает словарь с ответами.

### Ограничения
1. Использовать один Python-процесс.
2. Выполнять не более 10 запросов одновременно.
3. Реализовать оптимальным с точки зрения производительности и качества кода способом.

### Формат ответа
```python
{
    number: response,
    number + 1: response,
    number + 2: response,
    ...
    number + 50: response,
}
```

### Наивный пример функции (для ориентира)
```python
import requests


def my_func(number: int) -> dict[int, str]:
    url = "http://127.0.0.1:1337/test_api/"
    result = {}
    for i in range(number, number + 51):
        r = requests.get(f"{url}{i}")
        result[i] = r.text
    return result
```

## Запуск сервиса

### Через Docker Compose
```bash
docker compose up --build
```

Сервис будет доступен по адресу `http://127.0.0.1:1337/test_api/{number}`.

### Локально (Python 3.14)
```bash
pip install -r requirements.txt
WORKERS=10 NUMBER=13 python app.py
```

Переменные окружения:
- `WORKERS` — количество воркеров Uvicorn (по умолчанию `1`).
- `NUMBER` — битовый сдвиг для вычисления ответа `number << NUMBER` (по умолчанию `13`).

## Разработка и тестирование

```bash
pip install -r requirements-dev.txt
flake8 . --select=WPS
pytest -v
```
