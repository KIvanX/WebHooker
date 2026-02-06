import logging

from fastapi import FastAPI, Request

logging.basicConfig(level=logging.WARNING, format="%(asctime)s | %(levelname)s | %(message)s")

app = FastAPI(title="Web Hooker", version="0.1.0")

def get_client_ip(request: Request) -> str | None:
    headers = request.headers

    for header in ("cf-connecting-ip", "x-forwarded-for", "x-real-ip"):
        if header in headers:
            return headers[header].split(",")[0].strip()

    return request.client.host if request.client else None


@app.get("/health")
def health_check():
    return {"status": "OK"}


@app.api_route("/webhook", methods=["GET", "POST", "PUT", "PATCH", "DELETE"])
async def get_webhook(request: Request):
    query_params = dict(request.query_params)
    headers = dict(request.headers)

    try:
        body = await request.json()
    except Exception:
        body = (await request.body()).decode("utf-8", errors="ignore")

    logging.warning("=== WEBHOOK RECEIVED ===")
    logging.warning("IP: %s", get_client_ip(request))
    logging.warning("Method: %s", request.method)
    logging.warning("Path: %s", request.url.path)
    logging.warning("Query params: %s", query_params)
    logging.warning("Headers: %s", headers)
    logging.warning("Body: %s", body)
    logging.warning("========================")

    return {"status": "OK"}

