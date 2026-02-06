# Web Hooker

Простой webhook-inspector на FastAPI. Логирует:

- Заголовки (headers)
- Query параметры
- Тело запроса (body)
- IP отправителя

Поддерживает любые HTTP методы: GET, POST, PUT, PATCH, DELETE.

---

## Установка

```bash
git clone https://github.com/KIvanX/WebHooker
cd WebHooker

python -m venv venv
source venv/bin/activate   # Linux/macOS
# venv\Scripts\activate    # Windows

pip install fastapi uvicorn
```

## Запуск

Через start.sh:
```bash
chmod +x start.sh
./start.sh
```

Или напрямую:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

## Маршруты

GET /health — проверка состояния

ALL /webhook — ловит вебхуки, логирует IP, headers, query, body
