import pytest

def cache_result(func):
    cache = {}
    def wrapper(*args):
        if args in cache:
            return cache[args]

        result = func(*args)
        cache[args] = result

        return result

    wrapper.cache_clear = lambda: cache.clear()

    return wrapper


@cache_result
def square(x):
    print("Calculating")
    return x * x



print(square(5))
print(square(5))
print(square(6))


def test_function_result_cached(capsys):
    @cache_result
    def square(x):
        print("Calculating")
        return x * x

    assert square(5) == 25
    assert square(5) == 25

    captured = capsys.readouterr()
    assert captured.out.count("Calculating") == 1

def test_different_arguments_save_separately(capsys):
    @cache_result
    def square(x):
        print("Calculating")
        return x * x

    assert square(5) == 25
    assert square(6) == 36

    captured = capsys.readouterr()
    assert captured.out.count("Calculating") == 2

def test_multiple_positional_arguments():
    @cache_result
    def add(a, b):
        return a + b

    assert add(2, 3) == 5

def test_clear_cache():
    calls = 0
    @cache_result
    def square(x):
        nonlocal calls
        calls += 1
        return x * x

    square(5)
    square(5)
    assert calls == 1

    square.cache_clear()
    square(5)
    assert calls == 2

def test_exception_is_not_cached():
    calls = 0

    @cache_result
    def operation(x):
        nonlocal calls
        calls += 1
        raise ValueError("Something went wrong")

    with pytest.raises(ValueError):
        operation(5)

    with pytest.raises(ValueError):
        operation(5)

    assert calls == 2