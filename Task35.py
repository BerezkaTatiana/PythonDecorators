from functools import wraps
import pytest

def once_per_instance(func):
    executed_instances = {}

    @wraps(func)
    def wrapper(self, *args, **kwargs):

        if self in executed_instances:
            return None

        executed_instances[self] = True

        return func(self, *args, **kwargs)

    def reset(instance):
        executed_instances.pop(instance, None)

    wrapper.reset = reset

    return wrapper

class Service:
    @once_per_instance
    def initialize(self):
        print("Initialized")

a = Service()
b = Service()

a.initialize()
a.initialize()
b.initialize()
b.initialize()

def test_method_executes_only_once_per_instance(capsys):
    class Service:
        @once_per_instance
        def initialize(self):
            print("Initialized")

    a = Service()

    a.initialize()
    a.initialize()
    a.initialize()

    captured = capsys.readouterr()
    assert captured.out == "Initialized\n"

def test_each_instance_has_independent_state(capsys):
    class Service:
        @once_per_instance
        def initialize(self):
            print("Initialized")

    a = Service()
    b = Service()

    a.initialize()
    a.initialize()

    b.initialize()
    b.initialize()

    captured = capsys.readouterr()
    assert captured.out == "Initialized\nInitialized\n"

def test_reset_allows_method_to_execute_again(capsys):
    class Service:
        @once_per_instance
        def initialize(self):
            print("Initialized")

    a = Service()
    a.initialize()
    Service.initialize.reset(a)
    a.initialize()

    captured = capsys.readouterr()
    assert captured.out == "Initialized\nInitialized\n"