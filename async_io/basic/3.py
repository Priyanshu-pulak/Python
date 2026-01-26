# From async_io write python -m basic.3 to run this file

# This program will take 2 + 2 = 4 seconds to complete
import asyncio
from utils import calculate_time

async def fetch_data(id, delay):
    print(f"Fetching data with id: {id}...")
    await asyncio.sleep(delay)
    print("Data fetched for id:", id)
    return {"data": "Sample data", "id": id}


@calculate_time
# Defining main coroutine which will run other coroutines
async def main():
    # Sequential execution: Each await blocks until complete, preventing concurrency
    
    task1 = fetch_data(1, 2)  # Create a coroutine object
    task2 = fetch_data(2, 2)  # Create another coroutine object

    result1 = await task1  # Await the coroutine to get the result
    print(f"Received result: {result1}")

    result2 = await task2  # Await the second coroutine to get the result
    print(f"Received result: {result2}")

asyncio.run(main())
