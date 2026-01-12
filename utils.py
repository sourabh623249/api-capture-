import random
import asyncio

def random_mobile():
    return "9" + "".join(str(random.randint(0, 9)) for _ in range(9))

async def wait(seconds):
    await asyncio.sleep(seconds)