# From async_io write python -m basic.1 to run this file

# Creating task
import asyncio
from utils import calculate_time

async def fetch_data(id, delay):
    print(f"Fetching data with id: {id}...")
    await asyncio.sleep(delay)
    print("Data fetched for id:", id)
    return {"data": "Sample data", "id": id}


@calculate_time
async def main():
    # 1. Schedule both tasks immediately.
    # The Event Loop now has two tasks ready to go.
    task1 = asyncio.create_task(fetch_data(1, 2))
    task2 = asyncio.create_task(fetch_data(2, 3))
    task3 = asyncio.create_task(fetch_data(3, 1))
    
    # 2. At this point, the tasks are running in the background!
    # We can do other print statements or logic here while they run.
    print("Tasks are scheduled...")

    # 3. Now we ensure we wait for them to finish before closing the program.
    result1 = await task1
    result2 = await task2
    result3 = await task3

    print(result1, result2, result3)

    """ Alternate way to run multiple tasks concurrently
    results = await asyncio.gather(task1, task2, task3)
    print(results)
    """
    
    '''Alternate way without creating tasks explicitly
    results = await asyncio.gather(
        fetch_data(1, 2),
        fetch_data(2, 3),
        fetch_data(3, 1)
    )
    print(results)
    '''

# Total time: ~3 seconds (Because they ran at the same time)
if __name__ == "__main__":
    asyncio.run(main())
