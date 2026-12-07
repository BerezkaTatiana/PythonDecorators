import time, asyncio, pytest, inspect
from functools import wraps


def log_execution(func):
    if inspect.iscoroutinefunction(func):

        @wraps(func)
        async def wrapper(*args, **kwargs):
            start = time.perf_counter()
            func_name  = func.__name__
            print(f"Calling {func_name}")

            try:
                result = await func(*args, **kwargs)
                return result

            finally:
                end = time.perf_counter()
                execution_time = end - start
                print(f"Execution time: {execution_time:.4f} seconds")

        return wrapper

    else:
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time.perf_counter()
            func_name  = func.__name__
            print(f"Calling {func_name}")

            try:
                result = func(*args, **kwargs)
                return result
            finally:
                end = time.perf_counter()
                execution_time = end - start
                print(f"Execution time: {execution_time:.4f} seconds")

        return wrapper

@log_execution
async def fetch_data():
    await asyncio.sleep(0.1)
    return {"status": "ok"}

async def main():
    result = await fetch_data()
    print(result)

asyncio.run(main())

def test_regular_func_returns_result(capsys):
    @log_execution
    def add(a, b):
        return a + b

    result = add(3, 4)

    captured = capsys.readouterr()

    assert result == 7
    assert "Calling add" in captured.out
    assert "Execution time:" in captured.out

def test_async_function_returns_result(capsys):
    @log_execution
    async def fetch_data():
        await asyncio.sleep(0.01)
        return {"status": "ok"}

    result = asyncio.run(fetch_data())

    captured = capsys.readouterr()

    assert result == {"status": "ok"}
    assert "Calling fetch_data" in captured.out
    assert "Execution time:" in captured.out

def test_regular_function_propagates_exception(capsys):
    @log_execution
    def divide(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

    captured = capsys.readouterr()
    assert "Calling divide" in captured.out
    assert "Execution time:" in captured.out

def test_async_function_propagates_exception(capsys):
    @log_execution
    async def fetch_data():
        raise ValueError("Something went wrong")

    with pytest.raises(ValueError, match="Something went wrong"):
        asyncio.run(fetch_data())

    captured = capsys.readouterr()

    assert "Calling fetch_data" in captured.out
    assert "Execution time:" in captured.out

def test_preserves_function_metadata():
    @log_execution
    def get_user():
        return "User"

    assert get_user.__name__ == "get_user"



