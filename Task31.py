import time, pytest

class CallStatistics:
    def __init__(self, func):
        self.func = func
        self.total_calls = 0
        self.successful_calls = 0
        self.failed_calls = 0
        self.last_execution_time = 0
        self.total_execution_time = 0

    def __call__(self, *args, **kwargs):
        self.total_calls +=1
        start = time.perf_counter()

        try:
            result = self.func(*args, **kwargs)
            self.successful_calls += 1
            return result

        except Exception:
            self.failed_calls +=1
            raise


        finally:
            end = time.perf_counter()
            self.last_execution_time = end - start
            self.total_execution_time += self.last_execution_time



@CallStatistics
def divide(a, b):
    return a / b

divide(10, 2)

try:
    divide(10, 0)
except ZeroDivisionError:
    pass

print(divide.total_calls)
print(divide.successful_calls)
print(divide.failed_calls)
print(divide.last_execution_time)
print(divide.total_execution_time)

def test_total_calls_counts_all_calls():
    @CallStatistics
    def add(a, b):
        return a + b

    add(2, 3)
    add(0, 6)
    add(4, 7)

    assert add.total_calls == 3

def test_successful_calls_counts_successful_execution():
    @CallStatistics
    def add(a, b):
        return a + b

    add(2, 3)
    add(0, 6)

    assert add.successful_calls == 2

def test_failed_calls_counts_failed_execution():
    @CallStatistics
    def divide(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

    assert divide.failed_calls == 1

def test_statistics_are_independent_for_each_function():
    @CallStatistics
    def add(a, b):
        return a + b

    @CallStatistics
    def multiply(a, b):
        return a * b

    add(2, 3)
    add(4, 5)
    multiply(2, 3)

    assert add.total_calls == 2
    assert multiply.total_calls == 1

def test_failed_call_does_not_increase_successful_calls():
    @CallStatistics
    def divide(a, b):
        return a / b

    with pytest.raises(ZeroDivisionError):
        divide(10, 0)

    assert divide.failed_calls == 1
    assert divide.successful_calls == 0






