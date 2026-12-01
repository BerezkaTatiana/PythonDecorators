import pytest

def limit_calls(times):
    if times == 0 or times < 0:
        raise ValueError("Expected only positive arguments")

    def decorator(func):
        count = 0

        def wrapper(*args):
            nonlocal count
            count +=1

            if count > times:
                raise RuntimeError("The limit is exceeded")

            return func(*args)
        return wrapper
    return decorator

@limit_calls(2)
def send_request():
    return "Success"

print(send_request())
print(send_request())
print(send_request())

#Positive tests

def test_function_can_call_twice():
    @limit_calls(2)
    def send_request():
        return "Success"

    assert send_request() == "Success"
    assert send_request() == "Success"

#Negative tests

def test_third_time_raises_runtime_error():
    @limit_calls(2)
    def send_request():
        return "Success"

    send_request()
    send_request()

    with pytest.raises(RuntimeError):
        send_request()

def test_zero_limit_raise_value_error():
    with pytest.raises(ValueError):
        @limit_calls(0)
        def send_request():
            return "Success"

def test_negative_limit_raise_value_error():
    with pytest.raises(ValueError):
        @limit_calls(-1)
        def send_request():
            return "Success"

def test_failed_function_call_is_counted():
    @limit_calls(2)
    def send_request():
        raise ValueError("Request failed")

    with pytest.raises(ValueError):
        send_request()

    with pytest.raises(ValueError):
        send_request()

    with pytest.raises(RuntimeError):
        send_request()