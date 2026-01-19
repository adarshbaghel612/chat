import time
from fastapi import FastAPI, Request, HTTPException

app = FastAPI()

RATE_LIMIT = 3
WINDOW = 60  # seconds
clients = {}

@app.middleware("http")
async def rate_limiter(request: Request):
    ip = request.client.host
    now = time.time()

    if ip not in clients:
        clients[ip] = []

    clients[ip] = [t for t in clients[ip] if now - t < WINDOW]

    if len(clients[ip]) >= RATE_LIMIT:
        raise HTTPException(429, "Too many requests")

    clients[ip].append(now)

