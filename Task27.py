import pytest, time

def warn_if_slow(delay):
    def decorator (func):
        def wrapper():

            start = time.perf_counter()

            try:
                result = func()
                return result
            finally:
                end = time.perf_counter()
                execution_time = end - start

                if execution_time > delay:
                    print(func.__name__)
                    print(execution_time)

        return wrapper
    return decorator

@warn_if_slow(0.5)
def process():
    time.sleep(0.7)
    return "Done"

print(process())

def test_no_warning_if_function_is_fast(capsys):
    @warn_if_slow(0.5)
    def process():
        time.sleep(0.1)
        return "Done"

    result = process()

    captured = capsys.readouterr()
    assert result == "Done"
    assert captured.out == ""

def test_warning_if_function_is_slow(capsys):
    @warn_if_slow(0.5)
    def process():
        time.sleep(0.7)
        return "Done"

    result = process()

    captured = capsys.readouterr()
    assert result == "Done"
    assert 'process' in captured.out
    assert '0.' in captured.out

def test_warning_if_slow_function_raises_exception(capsys):
    @warn_if_slow(0.5)
    def process():
        time.sleep(0.7)
        raise ValueError("Something went wrong")

    with pytest.raises(ValueError, match="Something went wrong"):
        process()

    captured = capsys.readouterr()

    assert "process" in captured.out
    assert "0." in captured.out


    captured = capsys.readouterr()
