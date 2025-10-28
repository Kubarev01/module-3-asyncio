import asyncio
import json


async def stream_data():
    for i in range(1,11):
        data=f"DATA{i}"
        yield data
        await asyncio.sleep(1)

async def main():
    async for data in stream_data():
        print(f"Данные {data} получены")


if __name__ == "__main__":
    asyncio.run(main())
