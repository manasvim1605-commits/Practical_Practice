
import asyncio

# Asynchronous function 1
async def task1():
    print("Task 1 Started")
    await asyncio.sleep(2)
    print("Task 1 Completed")

# Asynchronous function 2
async def task2():
    print("Task 2 Started")
    await asyncio.sleep(1)
    print("Task 2 Completed")

# Main asynchronous function
async def main():
    print("Main Started")

    # Creating tasks
    t1 = asyncio.create_task(task1())
    t2 = asyncio.create_task(task2())

    # Waiting for both tasks
    await asyncio.gather(t1, t2)

    print("Main Completed")

# Running the main function
asyncio.run(main())
