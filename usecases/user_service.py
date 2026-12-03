from domain import User

from .user_repository import UserRepository
from .errors import UserNotFound

# Implements the application operations:
# using the repository whenever it needs to access or modify stored users
class UserService:

    def __init__(self, repository: UserRepository):
        self._repository = repository

    def get_user(self, user_id: int) -> User:
        user = self._repository.get(user_id)

        if user is None:
            raise UserNotFound(user_id)

        return user

    def create_user(
        self,
        name: str,
        interests: list[str],
        learning_goals: list[str]
    ) -> User:
        return self._repository.create(
            name, interests, learning_goals
        )

    def update_user(
        self,
        user_id: int,
        name: str | None = None,
        interests: list[str] | None = None,
        learning_goals: list[str] | None = None
    ) -> User:
        user = self.get_user(user_id)

        if name is not None:
            user.name = name

        if interests is not None:
            user.interests = interests

        if learning_goals is not None:
            user.learning_goals = learning_goals

        return self._repository.update(user)

    def delete_user(self, user_id: int) -> None:
        if not self._repository.delete(user_id):
            raise UserNotFound(user_id)
