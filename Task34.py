import time, asyncio, pytest
from functools import wraps

def async_measure_time(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        start = time.perf_counter()

        try:
            result = await func(*args, **kwargs)
            return result
        finally:
            end = time.perf_counter()
            execution_time = end - start
            print(f"Execution time: {execution_time:.4f} seconds")

    return wrapper

@async_measure_time
async def fetch_data():
    await asyncio.sleep(0.1)
    return {"status": "ok"}

async def main():
    result = await fetch_data()
    print(result)

asyncio.run(main())

def test_function_returns_correct_result():
    @async_measure_time
    async def fetch_data():
        await asyncio.sleep(0.01)
        return {"status": "ok"}

    result = asyncio.run(fetch_data())

    assert result == {"status": "ok"}

def test_function_prints_execution_time(capsys):
    @async_measure_time
    async def fetch_data():
        await asyncio.sleep(0.01)
        return "Done"

    asyncio.run(fetch_data())

    captured = capsys.readouterr()

    assert "Execution time:" in captured.out
    assert "seconds" in captured.out

def test_function_measures_time_if_exception(capsys):
    @async_measure_time
    async def fetch_data():
        await asyncio.sleep(0.01)
        raise ValueError("Something went wrong")

    with pytest.raises(ValueError, match="Something went wrong"):
        asyncio.run(fetch_data())

    captured = capsys.readouterr()

    assert "Execution time:" in captured.out
    assert "seconds" in captured.out