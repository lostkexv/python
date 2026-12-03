"""Lesson 11: asynchronous functions and coordinating I/O-style tasks."""

import asyncio


async def pretend_io_task(name: str, delay: float) -> str:
    """Simulate waiting for an I/O operation without blocking the event loop."""
    if delay < 0:
        raise ValueError("Delay cannot be negative.")
    print(f"Starting {name}")
    await asyncio.sleep(delay)
    return f"Finished {name}"


async def run_tasks_concurrently() -> list[str]:
    """Run independent tasks concurrently and collect their results."""
    return await asyncio.gather(
        pretend_io_task("profile request", 0.3),
        pretend_io_task("settings request", 0.2),
        pretend_io_task("notification request", 0.1),
    )


async def main() -> None:
    results = await run_tasks_concurrently()
    for result in results:
        print(result)


if __name__ == "__main__":
    asyncio.run(main())
