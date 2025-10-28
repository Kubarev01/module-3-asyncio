import asyncio
import random
import httpx

url = "http://example.com"

lock = asyncio.Lock()
async def task1(i):
    async with lock:
            client = httpx.AsyncClient()
            print(f"Задача  {i} захватила блокировку")
            r = await client.get(url)
            print(f"Результат: {r.status_code} код")
            print(f"Задача {i} освободила блокировку")

async def main():
    tasks = [await task1(i) for i in range(1,11)]
    await asyncio.gather(task1(*tasks))


if __name__ == "__main__":

    asyncio.run(main())
