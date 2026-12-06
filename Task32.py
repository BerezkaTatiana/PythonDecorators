import pytest

registry = {}

def register(name):
    def decorator(func):
        if name in registry:
            raise ValueError(f"Name '{name}' is already registered")

        registry[name] = func
        return func
    return decorator

@register("create_user")
def create_user():
    return "Created"

@register("delete_user")
def delete_user():
    return "Deleted"

print(registry)

def test_function_is_registered():
    @register("new_user")
    def create_user():
        return "Newest"

    assert "new_user" in registry

def test_registry_stores_function_reference():
    @register("admin")
    def admin_user():
        return "admin"

    assert registry["admin"] is admin_user

def test_function_registers_during_definition():
    name = "viewer"

    @register(name)
    def viewer_user():
        return "viewer"

    assert name in registry

def test_duplicate_name_raises_value_error():
    @register("duplicate_user")
    def first_user():
        return "First"

    with pytest.raises(ValueError):
        @register("duplicate_user")
        def second_user():
            return "Second"
