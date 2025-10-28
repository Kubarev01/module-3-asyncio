import asyncio
import time

async def main():
    print("Запуск основного потока")

    task = asyncio.create_task(asyncio.to_thread(time.sleep, 5))

    for i in range(5):
        print(f"Event loop работает {i+1} сек")
        await asyncio.sleep(1)
    await task
    print("time.sleep завершён")


if __name__ == "__main__":
    asyncio.run(main())