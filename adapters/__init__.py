# Outgoing adapters in Clean Architecture.
# Implements interfaces defined by the application layer.
# Responsible for communication with databases and external systems.
#
# Depends on the application and domain layers.
# Encapsulates infrastructure-specific implementation details.
from .postgres_repository import PostgresUserRepository