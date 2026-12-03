from domain import User
from usecases import UserRepository


# TODO: almost everything
class PostgresUserRepository(UserRepository):

    def __init__(self, database_url: str):
        self._database_url = database_url
