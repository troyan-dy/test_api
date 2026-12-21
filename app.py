import asyncio
import os
import random

import uvicorn
from fastapi import FastAPI

WORKERS = int(os.environ.get("WORKERS", "1"))
NUMBER = int(os.environ.get("NUMBER", "13"))
HOST = "0.0.0.0"
PORT = 1337
app = FastAPI()


@app.get("/test_api/{number:int}")
async def root(number: int) -> int:
    await asyncio.sleep(random.random())
    return number << NUMBER


if __name__ == "__main__":
    uvicorn.run("app:app", host=HOST, port=PORT, workers=WORKERS)
