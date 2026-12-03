# Defines application-specific exceptions independently of external frameworks:
# Allows use cases to communicate failures without relying on HTTP or infrastructure
class UserNotFound(Exception):
    def __init__(self, user_id: int):
        super().__init__(f"User {user_id} not found")
        self.user_id = user_id
