from Task19 import log_calls
from Task24 import measure_time
from Task26 import retry
from Task28 import validate_result

calls = 0
@log_calls
@measure_time
@retry(attempts=3, exceptions=(ConnectionError,))
@validate_result(lambda result: result is not None)
def get_user(user_id):
    global calls
    calls += 1

    if calls == 1:
        raise ConnectionError("Connection failed")
    return {"id": user_id, "name": "Bob"}

if __name__ == "__main__":
    print(get_user(10))
    print("Total calls:", calls)

# The decorators are ordered so that logging and time measurement wrap the retry mechanism.
# This ensures that logging and execution time measurement happen only once per function call,
# covering all retry attempts. The function itself is executed again on each retry,
# while the result is validated only after a successful execution.

def test_test_logging_runs_once(capsys):
    calls = 0

    @log_calls
    @measure_time
    @retry(attempts=3, exceptions=(ConnectionError,))
    @validate_result(lambda result: result is not None)
    def get_user(user_id):
        nonlocal calls
        calls += 1

        if calls == 1:
            raise ConnectionError("Connection failed")
        return {"id": user_id, "name": "Bob"}

    result = get_user(10)

    captured = capsys.readouterr()

    assert result == {"id": 10, "name": "Bob"}
    assert calls == 2
    assert captured.out.count("Calling wrapper") == 1

def test_function_retries_twice():
    assert get_user(10) == {"id": 10, "name": "Bob"}
    assert calls == 2


@retry(attempts=3, exceptions=(ConnectionError,))
@log_calls
@measure_time
@validate_result(lambda result: result is not None)
def get_user(user_id):
    global calls
    calls += 1

    if calls == 1:
        raise ConnectionError("Connection failed")
    return {"id": user_id, "name": "Bob"}

if __name__ == "__main__":
    print(get_user(10))
    print("Total calls:", calls)

# With this decorator order, logging and execution time measurement happen on every retry attempt
# because both decorators are placed inside retry. If the first attempt raises ConnectionError
# and the second succeeds, log_calls and measure_time execute twice, get_user is called twice,
# and the result validation runs once after a successful execution.

def test_logging_runs_for_each_attempt(capsys):
    calls = 0

    @retry(attempts=3, exceptions=(ConnectionError,))
    @log_calls
    @measure_time
    @validate_result(lambda result: result is not None)
    def get_user(user_id):
        nonlocal calls
        calls += 1

        if calls == 1:
            raise ConnectionError("Connection failed")
        return {"id": user_id, "name": "Bob"}

    result = get_user(10)

    captured = capsys.readouterr()

    assert captured.out.count("Calling wrapper") == 2

