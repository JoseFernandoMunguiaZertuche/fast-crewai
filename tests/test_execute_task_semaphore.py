import asyncio


def test_execute_task_waits_for_free_slot():
    from fast_crewai.tasks import AcceleratedTaskExecutor

    executor = AcceleratedTaskExecutor(max_concurrent_tasks=2, use_rust=False)
    running = 0
    peak = 0

    async def work():
        nonlocal running, peak
        running += 1
        peak = max(peak, running)
        await asyncio.sleep(0.01)
        running -= 1
        return True

    async def main():
        results = await asyncio.gather(*(executor.execute_task(work) for _ in range(5)))
        assert results == [True] * 5
        assert peak == 2

    asyncio.run(main())


def test_executor_reused_in_a_second_event_loop():
    from fast_crewai.tasks import AcceleratedTaskExecutor

    executor = AcceleratedTaskExecutor(max_concurrent_tasks=1, use_rust=False)

    async def slow():
        await asyncio.sleep(0.01)
        return True

    async def contend():
        return await asyncio.gather(*(executor.execute_task(slow) for _ in range(3)))

    assert asyncio.run(contend()) == [True] * 3
    assert asyncio.run(contend()) == [True] * 3
