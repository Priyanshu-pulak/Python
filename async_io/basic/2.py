# From async_io write python -m basic.2 to run this file
import asyncio

# from enum import Enum
# from enum import auto

async def fetch_data(delay):
    print("Fetching data...")
    await asyncio.sleep(delay)
    print("Data fetched")
    return {"data": "Sample data"}


async def main():
    print("Starting main coroutine")
    task = fetch_data(2)  # Create a coroutine object(task)
    print(f"task : {task}")
    
    # Pause execution here to allow other tasks to run while waiting for the I/O operation
    result = await task
    print(f"Received result: {result}")
    print("Main coroutine finished")

if __name__ == "__main__":
    asyncio.run(main())
