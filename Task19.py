from functools import wraps
import pytest

def log_calls(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        print(f"Args: {args}")
        print(f"Kwargs: {kwargs}")

        result = func(*args, **kwargs)

        print(f"Result: {result}")
        return result

    return wrapper


@log_calls
def add(a, b):
    return a + b

if __name__ == "__main__":
    add(2, 3)

#Positive tests

def test_returns_correct_result(capsys):
    @log_calls
    def add(a, b):
        return a + b

    add(2, 3)

    captured = capsys.readouterr()
    assert "Result: 5" in captured.out

def test_returns_correct_name(capsys):
    @log_calls
    def add(a, b):
        return a + b

    add(2, 3)

    captured = capsys.readouterr()
    assert "Calling add" in captured.out

def test_returns_correct_positional_arguments(capsys):
    @log_calls
    def add(a, b):
        return a + b

    add(2, 3)

    captured = capsys.readouterr()
    assert "Args: (2, 3)" in captured.out

def test_returns_correct_keyword_arguments(capsys):
    @log_calls
    def multiply(a, b):
        return a * b

    multiply(a=2, b=4)

    captured = capsys.readouterr()
    assert "Kwargs: {'a': 2, 'b': 4}" in captured.out

#Negative tests:

def test_propagates_exception():
    @log_calls
    def divide(a, b):
        return a/b

    with pytest.raises(ZeroDivisionError):
        divide(10/0)

def test_not_returns_result_after_exception(capsys):
    @log_calls
    def divide(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide(10 / 0)

    captured = capsys.readouterr()
    assert "Result:" not in captured.out
