import asyncio
import functools
import time

def calculate_time(func):
    """Decorator that measures execution time of sync or async functions."""
    if asyncio.iscoroutinefunction(func):

        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            start = time.time()
            result = await func(*args, **kwargs)
            end = time.time()
            print(f"Total time taken by {func.__name__}: {end - start} seconds")
            return result

        return wrapper
    else:

        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start = time.time()
            result = func(*args, **kwargs)
            end = time.time()
            print(f"Total time taken by {func.__name__}: {end - start} seconds")
            return result

        return wrapper