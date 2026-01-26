# From async_io write python -m basic.1 to run this file

import asyncio

#coroutine function
async def main():
    print("Start of the main coroutine")

#coroutine object
coroutine_obj = main() # It will not run the coroutine, just creates the coroutine object
print(coroutine_obj)

# asyncio.run -> It will start the event loop by running the coroutine object
asyncio.run(main())