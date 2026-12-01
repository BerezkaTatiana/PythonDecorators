import pytest

def validate_types(*expected_types):
    def decorator(func):
        def wrapper(*args):
            if len(args) != len(expected_types):
                raise TypeError(
                    f"Expected {len(expected_types)} arguments, "
                    f"but got {len(args)}"
                )

            for index in range(len(args)):
                arg = args[index]
                expected_type = expected_types[index]

                if not isinstance(arg, expected_type) or (expected_type is int and isinstance(arg, bool)):
                    raise TypeError(
                        f"Argument {index + 1} must be "
                        f"{expected_type.__name__}, "
                        f"but got {type(arg).__name__}"
                    )
            return func(*args)

        return wrapper
    return decorator


@validate_types(int, int)
def add(a, b):
    return a + b


print(add(2, 3))
print(add("2", 3))

#Positive tests

def test_add_two_int():
    @validate_types(int, int)
    def add(a, b):
        return a + b

    assert add(2, 3) == 5

#Negative tests

def test_error_of_first_argument_type():
    @validate_types(int, int)
    def add(a, b):
        return a + b

    with pytest.raises(TypeError):
        add("2", 3)

def test_error_of_second_argument_type():
    @validate_types(int, int)
    def add(a, b):
        return a + b

    with pytest.raises(TypeError):
        add(2, "3")

def test_error_of_wrong_number_arguments():
    @validate_types(int, int)
    def add(a, b):
        return a + b

    with pytest.raises(TypeError):
        add(2)

def test_error_of_too_many_arguments():
    @validate_types(int, int)
    def add(a, b):
        return a + b

    with pytest.raises(TypeError):
        add(2, 3, 4, 5)

def test_error_bool_isnot_acceptable_asfirst():
    @validate_types(int, int)
    def add(a, b):
        return a + b

    with pytest.raises(TypeError):
        add(True, 3)

def test_error_bool_isnot_acceptable_assecond():
    @validate_types(int, int)
    def add(a, b):
        return a + b

    with pytest.raises(TypeError):
        add(3, False)