import asyncio
import time


async def t1():
    await asyncio.sleep(1)

async def t2():
    await asyncio.sleep(2)

async def t3():
    await asyncio.sleep(3)


async def main():
    start_time = time.time()
    await asyncio.gather(t1(),t2(),t3())
    end_time = time.time()
    res_time = end_time-start_time
    print("Время выполнения: ", round(res_time,3))


if __name__ == "__main__":
    asyncio.run(main())