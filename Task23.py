import pytest

def repeat(times):
    if times < 1:
        raise ValueError("Expected positive value")

    def decorator(func):

        def wrapper(*args, **kwargs):
            result = None
            for _ in range(times):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator

@repeat(3)
def hello():
    print("Hello")

hello()

#Positive cases

def test_function_is_called_3_times(capsys):
    @repeat(3)
    def hello():
        print("Hello")

    hello()

    captured = capsys.readouterr()
    assert captured.out == "Hello\nHello\nHello\n"

def test_function_returns_last_result():
    @repeat(3)
    def multiply(a, b):
        return a * b

    assert multiply(2, 4) == 8

def test_function_accepts_keyword_arguments():
    @repeat(2)
    def add(a, b):
        return a + b

    assert add(a=3, b=5) == 8

#Negative tests

def test_zero_argument_raises_value_error():
    with pytest.raises(ValueError):
        @repeat(0)
        def hello():
            print("Hello")

def test_negative_argument_raises_value_error():
    with pytest.raises(ValueError):
        @repeat(-1)
        def hello():
            print("Hello")



