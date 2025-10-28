import asyncio
import random


async def task1():
    await asyncio.wait_for( asyncio.sleep(5),timeout=2)


async def main():
    await asyncio.gather(task1())


if __name__ == "__main__":

    asyncio.run(main())
