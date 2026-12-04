"""Call a small FastAPI application with HTTPX in the same process."""

import asyncio

import httpx
from fastapi import FastAPI

app = FastAPI()


@app.get("/total")
def total(first: int, second: int) -> dict[str, int]:
    return {"total": first + second}


@app.get("/meters/{meter_id}")
def meter(meter_id: str, district: str | None = None) -> dict[str, str | None]:
    return {"meter": meter_id, "district": district}


@app.put("/reports")
def report(readings: list[int]) -> dict[str, int]:
    return {"count": len(readings), "total": sum(readings)}


async def main() -> None:
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://course.test") as client:
        response = await client.get("/total", params={"first": 7, "second": 20})
        response.raise_for_status()
        print(response.content, response.text, response.json())
        response = await client.get("/meters/M-01", params={"district": "Al-Malaz"})
        response.raise_for_status()
        print(response.json())
        response = await client.put("/reports", json=[7, 20])
        response.raise_for_status()
        print(response.json())


if __name__ == "__main__":
    asyncio.run(main())
