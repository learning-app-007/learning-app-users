"""
Temporary smoke test for Clean Architecture.
TODO: Delete once proper automated tests are implemented.
"""

from datetime import datetime, timezone

from domain import User
from usecases import UserRepository, UserService, UserNotFound

# Test domain entity
user = User(
    id=1,
    name="Test User",
    created_at=datetime.now(timezone.utc),
    interests=["Python"],
    learning_goals=["Cloud Computing"]
)

assert user.id == 1
assert user.name == "Test User"

print("[PASS] Domain entity")


# Test repository abstraction
try:
    UserRepository()
except TypeError:
    print("[PASS] Repository cannot be instantiated directly")
else:
    raise AssertionError("Repository should be abstract")

# Temporary repository for testing dependency injection.
# Does not require PostgreSQL or any external infrastructure.
class FakeUserRepository(UserRepository):

    def get(self, user_id: int) -> User | None:
        return user if user_id == user.id else None

    def create(self, name, interests, learning_goals):
        raise NotImplementedError

    def update(self, user):
        raise NotImplementedError

    def delete(self, user_id):
        raise NotImplementedError


# Test dependency injection and application logic
repository = FakeUserRepository()
service = UserService(repository)

assert service.get_user(1) == user

print("[PASS] Application service and dependency injection")


# Test application-specific exception
try:
    service.get_user(999)
except UserNotFound:
    print("[PASS] Application exception handling")
else:
    raise AssertionError("Expected UserNotFound")

print("All smoke tests passed.")
