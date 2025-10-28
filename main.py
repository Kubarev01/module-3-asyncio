import asyncio
import random



async def producer(queue):
    for i in range(1,11):
        item = f"task #{i}"
        await queue.put(item = item)
        print(f"Produced: {item}")
        await asyncio.sleep(random.uniform(0.1,0.5))


async def consumer(queue):
    while 1:
        item = await queue.get()
        if item is None:
            break
        print(f"consumed: {item}")
        await asyncio.sleep(random.uniform(0.1,0.5))



async def main():
    queue = asyncio.Queue()
    await asyncio.gather(producer(queue),consumer(queue))


if __name__ == "__main__":

    asyncio.run(main())
