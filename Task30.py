import pytest

def require_role(user_role):
    def decorator(func):
        def wrapper(*args, **kwargs):
            user = args[0]

            if user_role == user["role"]:
                result = func(*args, **kwargs)
                return result
            else:
                raise PermissionError("Your role has insufficient permissions")
        return wrapper
    return decorator

@require_role("admin")
def delete_user(user, user_id):
    return f"Deleted {user_id}"

admin = {"name": "Alex", "role": "admin"}
guest = {"name": "Bob", "role": "guest"}

print(delete_user(admin, 125))
#print(delete_user(guest, 120))

def test_admin_can_delete_user():
    @require_role("admin")
    def delete_user(user, user_id):
        return f"Deleted {user_id}"

    admin = {"name": "Alex", "role": "admin"}

    assert delete_user(admin, 125) == 'Deleted 125'

def test_quest_cannot_delete_user():
    @require_role("admin")
    def delete_user(user, user_id):
        return f"Deleted {user_id}"

    guest = {"name": "Bob", "role": "guest"}

    with pytest.raises(PermissionError):
        delete_user(guest, 132)

def test_function_is_not_executed_without_permission():
    calls = 0

    @require_role("admin")
    def delete_user(user, user_id):
        nonlocal calls
        calls += 1
        return f"Deleted {user_id}"

    guest = {"name": "Bob", "role": "guest"}

    with pytest.raises(PermissionError):
        delete_user(guest, 125)

    assert calls == 0
