import asyncio
import json


import aiofiles

'''
На момент выполенения 3 модуля у меня нет доступа к 1-ому модулю =>
я сделал кастомные данные
'''


data = {
    "name": "John Doe",
    "age": 30,
    "isStudent": False,
    "courses": ["Math", "History"]
}


async def fetch_data():
    async with aiofiles.open("data1.json","w") as f:
        await f.write(json.dumps(data,indent=4))



async def main():
    await asyncio.gather(fetch_data())


if __name__ == "__main__":
    asyncio.run(main())
