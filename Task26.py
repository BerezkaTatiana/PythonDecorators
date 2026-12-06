import time, pytest

def retry(attempts, exceptions, delay=0):

    def decorator(func):

        def wrapper(*args, **kwargs):
            for attempt in range(attempts):
                try:
                    return func(*args, **kwargs)

                except exceptions:
                    if attempt == attempts - 1:
                        raise

                    time.sleep(delay)
        return wrapper
    return decorator

@retry(attempts=3, exceptions=(ConnectionError,), delay=1)
def get_data():
    print("Trying to connect")
    raise ConnectionError("Connection failed")

if __name__ == "__main__":
    get_data()

def test_function_succeeds_on_first_attempt():
    calls = 0

    @retry(attempts=3, exceptions=(ConnectionError,))
    def get_data():
        nonlocal calls
        calls += 1
        return "Success"

    assert get_data() == "Success"
    assert calls == 1


def test_function_retries_after_exception():
    calls = 0

    @retry(attempts=3, exceptions=(ConnectionError,))
    def get_data():
        nonlocal calls
        calls += 1

        if calls < 3:
            raise ConnectionError("Connection failed")

        return "Success"

    assert get_data() == "Success"
    assert calls == 3


def test_last_exception_is_raised():
    calls = 0

    @retry(attempts=3, exceptions=(ConnectionError,))
    def get_data():
        nonlocal calls
        calls += 1
        raise ConnectionError("Connection failed")

    with pytest.raises(ConnectionError, match="Connection failed"):
        get_data()

    assert calls == 3


def test_other_exception_is_not_retried():
    calls = 0

    @retry(attempts=3, exceptions=(ConnectionError,))
    def get_data():
        nonlocal calls
        calls += 1
        raise ValueError("Invalid data")

    with pytest.raises(ValueError, match="Invalid data"):
        get_data()

    assert calls == 1