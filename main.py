import asyncio


async def main():
    await fetch_data()

async def fetch_data():
    await asyncio.sleep(1)


if __name__ == "__main__":
    asyncio.run(main())