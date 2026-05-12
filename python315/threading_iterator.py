from concurrent.futures import ThreadPoolExecutor
import threading
lazy import time
lazy from typing import Hashable, Iterable, Iterator


def squares(n: int) -> Iterator[int]:
    for x in range(n):
        yield x * x


def consume[T: Hashable](iterable: Iterable[T]) -> list[T]:
    items = []
    for item in iterable:
        items.append(item)
        time.sleep(0.1)
    return items


print("Splitting the source")
source = threading.serialize_iterator(squares(10))

with ThreadPoolExecutor() as executor:
    fut1 = executor.submit(consume, source)
    fut2 = executor.submit(consume, source)

    print("consumer1", fut1.result())
    print("consumer2", fut2.result())

print()

print("Duplicating the source")

source1, source2 = threading.concurrent_tee(squares(10), n=2)

with ThreadPoolExecutor() as executor:
    fut1 = executor.submit(consume, source1)
    fut2 = executor.submit(consume, source2)

    print("consumer1", fut1.result())
    print("consumer2", fut2.result())
