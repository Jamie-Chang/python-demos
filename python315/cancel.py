import asyncio
from contextlib import suppress


async def wait_for_interrupt() -> bool:
    # Simulate polling or watching for some event
    await asyncio.sleep(5)
    return True


async def run():
    while True:
        print("Running")
        await asyncio.sleep(1)


class Interrupt(Exception): ...


async def old_main() -> None:
    async def wait_and_interrupt():
        if await wait_for_interrupt():
            raise Interrupt()

    with suppress(Interrupt):
        async with asyncio.TaskGroup() as tg:
            tg.create_task(run())
            tg.create_task(wait_and_interrupt())


async def main() -> None:
    async with asyncio.TaskGroup() as tg:
        tg.create_task(run())
        if await wait_for_interrupt():
            tg.cancel()


if __name__ == "__main__":
    asyncio.run(old_main())
