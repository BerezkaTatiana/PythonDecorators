import pytest

def count_calls(func):
    def wrapper():
        wrapper.call_count += 1
        return func()

    wrapper.call_count = 0
    return wrapper


@count_calls
def hello():
    return "Hello"

hello()
hello()
hello()
print(hello.call_count)

#Positive tests

def test_counts_function():
    @count_calls
    def hello():
        return "Hello"

    hello()
    hello()
    hello()

    assert hello.call_count == 3

def test_counts_for_different_functions():
    @count_calls
    def hello():
        return "Hello"

    hello()
    hello()

    @count_calls
    def goodbye():
        return "GoodBye"

    goodbye()

    assert hello.call_count == 2
    assert goodbye.call_count == 1

#Negative tests

def test_counter_increases_only_once_per_call():
    @count_calls
    def hello():
        return "Hello"

    hello()

    assert hello.call_count == 1

def test_counter_not_increases_without_call():
    @count_calls
    def hello():
        return "Hello"

    assert hello.call_count == 0