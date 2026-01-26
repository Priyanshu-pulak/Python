# Task Group example using asyncio.TaskGroup
# This script demonstrates scheduling multiple coroutines concurrently and timing the total execution using a decorator.

# Creating task
import asyncio
from utils import calculate_time

async def fetch_data(id, delay):
    # Simulate an I/O-bound operation by sleeping for 'delay' seconds.
    # Prints before and after to show concurrency behavior.
    print(f"Fetching data with id: {id}...")
    await asyncio.sleep(delay)
    print("Data fetched for id:", id)
    return {"data": "Sample data", "id": id}

@calculate_time
async def main():
    # Collect TaskGroup-created tasks so we can fetch their results
    tasks = []

    # 'asyncio.TaskGroup' runs child tasks concurrently and waits
    # for all to finish when the context manager exits.
    async with asyncio.TaskGroup() as tg:
        # Create three tasks with varying sleep durations.
        for i, sleep_time in enumerate([2, 1, 3], start = 1):
            tasks.append(tg.create_task(fetch_data(i, sleep_time)))

    # After the TaskGroup context exits, all tasks are complete.
    # `task.result()` retrieves each task's return value.
    results = [task.result() for task in tasks]
    for result in results:
        # Print each result dictionary for future reference.
        print(result)


# Total time: ~3 seconds (Because they ran at the same time)
if __name__ == "__main__":
    asyncio.run(main())
