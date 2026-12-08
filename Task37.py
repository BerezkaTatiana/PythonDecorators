from functools import wraps
from collections import OrderedDict
import pytest

def limited_cache(maxsize):

    if maxsize < 0:
        raise ValueError("Maxsize must be non-negative")

    def decorator(func):
        cache = OrderedDict()

        found = 0
        not_found = 0

        @wraps(func)
        def wrapper(*args):

             nonlocal found, not_found

             if args in cache:
                 found += 1
                 cache.move_to_end(args)
                 return cache[args]

             not_found += 1
             result = func(*args)

             if maxsize > 0:
                 cache[args] = result
                 if len(cache) > maxsize:
                    cache.popitem(last=False)

             return result

        def cache_clear():
            nonlocal found, not_found

            cache.clear()
            found = 0
            not_found = 0

        def cache_info():
            return {
                "found": found,
                "not_found":  not_found,
                "maxsize":  maxsize,
                "currsize": len(cache)
            }
        wrapper.cache_clear = cache_clear
        wrapper.cache_info = cache_info

        return wrapper

    return decorator

@limited_cache(maxsize=3)
def multiply(a, b):
    return a * b

multiply(2, 3)

def test_cache_returns_cached_result():

    calls = 0

    @limited_cache(maxsize=3)
    def multiply(a, b):
        nonlocal calls
        calls += 1
        return a * b

    assert multiply(2, 3) == 6
    assert multiply(2, 3) == 6

    assert calls == 1

def test_cache_info():

    @limited_cache(maxsize=3)
    def add(a, b):
        return a + b

    add(2, 3)
    add(2, 3)
    add(4, 5)

    assert add.cache_info() == {
        "found": 1,
        "not_found": 2,
        "maxsize": 3,
        "currsize": 2
    }

def test_cache_clear():

    @limited_cache(maxsize=3)
    def add(a, b):
        return a + b

    add(2, 3)
    add(2, 3)

    add.cache_clear()

    assert add.cache_info() == {
        "found": 0,
        "not_found": 0,
        "maxsize": 3,
        "currsize": 0
    }

def test_zero_maxsize():

    calls = 0

    @limited_cache(maxsize=0)
    def calculate(x):
        nonlocal calls
        calls += 1
        return x * 2

    assert calculate(5) == 10
    assert calculate(5) == 10

    assert calls == 2

def test_negative_maxsize():

    with pytest.raises(ValueError):

        @limited_cache(maxsize=-1)
        def calculate(x):
            return x * 2