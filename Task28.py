import pytest

def validate_result(predicate):
    def decorator(func):
        def wrapper(*args, **kwargs):

            result = func(*args, **kwargs)
            if predicate(result):
                return result
            else:
                raise ValueError("Invalid result")
        return wrapper
    return decorator

@validate_result(lambda x: x > 0)
def calculate():
    return 10

if __name__ == "__main__":
    print(calculate())

def test_function_returns_correct_result():
    @validate_result(lambda x: x > 0)
    def calculate():
        return 10

    result = calculate()
    assert 10 == result

def test_function_raises_value_error_if_result_incorrect():
    @validate_result(lambda x: x > 0)
    def calculate():
        return 0

    with pytest.raises(ValueError, match="Invalid result"):
        calculate()


def test_function_with_argumrnts():
    @validate_result(lambda x: x > 0)
    def calculate(a, b):
        return a + b

    result = calculate(a = 3, b = 4)
    assert 7 == result