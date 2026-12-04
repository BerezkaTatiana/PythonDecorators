import pytest

def track_history(func):

    history = []

    def wrapper(*args, **kwargs):

        try:
            result = func(*args, **kwargs)
            history.append({
                "args": args,
                "kwargs": kwargs,
                "result": result
            })

            return result

        except Exception as error:
            history.append({
                "args": args,
                "kwargs": kwargs,
                "exception": type(error).__name__
            })

            raise

    wrapper.history = history
    return wrapper

@track_history
def add(a, b):
    return a + b

add(1, 2)
add(3, 4)
print(add.history)

def test_history_stores_function_calls():
    @track_history
    def add(a, b):
        return a + b

    add(1, 2)
    add(3, 4)

    assert add.history == [
        {"args": (1, 2), "kwargs": {}, "result": 3},
        {"args": (3, 4), "kwargs": {}, "result": 7}
    ]

def test_history_is_independent_for_each_function():
    @track_history
    def add(a, b):
        return a + b

    @track_history
    def multiply(a, b):
        return a * b

    add(2, 3)
    multiply(2, 3)

    assert len(add.history) == 1
    assert len(multiply.history) == 1

    assert add.history[0]["result"] == 5
    assert multiply.history[0]["result"] == 6

def test_history_stores_exception():
    @track_history
    def divide(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

    assert divide.history == [
        {
            "args": (10, 0),
            "kwargs": {},
            "exception": "ZeroDivisionError"
        }
    ]

def test_history_continues_after_exception():
    @track_history
    def divide(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

    result = divide(10, 2)

    assert result == 5
    assert len(divide.history) == 2
    assert divide.history[1]["result"] == 5