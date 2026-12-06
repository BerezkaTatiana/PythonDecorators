import time, pytest

def measure_time(func):
    def wrapper(*args, **kwargs):
        start = time.perf_counter()

        try:
            result = func(*args, **kwargs)
            return result
        finally:
            end = time.perf_counter()
            execution_time = end - start
            print(execution_time)

    return wrapper

@measure_time
def slow_operation():
    time.sleep(0.2)
    return "Done"

if __name__ == "__main__":
    print(slow_operation())

#Positive tests

def test_function_returns_correct_value():
    @measure_time
    def slow_operation():
        time.sleep(0.2)
        return "Done"

    assert slow_operation() == "Done"

def test_function_execution_time_is_printed(capsys):
    @measure_time
    def slow_operation():
        time.sleep(0.2)
        return "Done"

    slow_operation()

    captured = capsys.readouterr()
    assert  captured.out.strip() != ""
    assert float(captured.out.strip()) >= 0.1

#Negative tests

def test_execution_time_is_printed_when_exception_occurs(capsys):
    @measure_time
    def slow_operation():
        time.sleep(0.2)
        raise ValueError

    with pytest.raises(ValueError):
        slow_operation()

    captured = capsys.readouterr()
    assert captured.out.strip() != ""
    assert float(captured.out.strip()) >= 0.1

