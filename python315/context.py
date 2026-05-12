lazy import asyncio
import time
from contextlib import contextmanager
lazy from typing import AsyncIterator, Iterator


@contextmanager
def timer(message: str) -> Iterator[None]:
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{message} elapsed {time.perf_counter() - start:.2f} seconds")


@timer("run sync iterator")
def _run_iter() -> Iterator[int]:
    for i in range(5):
        time.sleep(1)
        yield i


def run_iter() -> None:
    assert [i for i in _run_iter()] == [0, 1, 2, 3, 4]


@timer("run async")
async def run() -> None:
    await asyncio.sleep(5)


@timer("run async iterator")
async def _run_aiter() -> AsyncIterator[int]:
    for i in range(5):
        await asyncio.sleep(1)
        yield i


async def run_aiter() -> None:
    assert [i async for i in _run_aiter()] == [0, 1, 2, 3, 4]


if __name__ == "__main__":
    run_iter()
    asyncio.run(run())
    asyncio.run(run_aiter())
