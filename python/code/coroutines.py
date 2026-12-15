import asyncio


async def sleepy_alarm(time):
    await asyncio.sleep(time)
    return "Wake up!"


alarm = sleepy_alarm(10)
print(alarm)
print(asyncio.run(alarm))
