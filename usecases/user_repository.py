from abc import ABC, abstractmethod
from domain import User

# Defines the abstract contract for accessing and persisting User entities:
# Allows the application layer to perform CRUD operations without depending on a specific database.
# (concrete repository adapters must provide implementations of all abstract methods)
#
# Methods contain only "pass" = we define what operations must exist, not how they are performed.
class UserRepository(ABC):

    @abstractmethod
    def get(self, user_id: int) -> User | None:
        pass

    @abstractmethod
    def create(
        self,
        name: str,
        interests: list[str],
        learning_goals: list[str]
    ) -> User:
        pass

    @abstractmethod
    def update(self, user: User) -> User:
        pass

    @abstractmethod
    def delete(self, user_id: int) -> bool:
        pass
