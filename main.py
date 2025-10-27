import asyncio
import httpx


URL = "http://example.com"

async def fetch(client, url, i):
    resp = await client.get(url)
    print(f"Request {i} status: {resp.status_code}")
    return resp.text

async def main():
    async with httpx.AsyncClient() as client:
        tasks = [fetch(client, URL, i) for i in range(1, 101)]
        await asyncio.gather(*tasks)


if __name__ == "__main__":
    asyncio.run(main())
