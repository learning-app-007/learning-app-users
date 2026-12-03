# Web layer (incoming adapter) in Clean Architecture.
# Responsible for HTTP endpoints, request/response validation
# and communication between external clients and application use cases.
#
# Dependencies point inwards towards the application and domain layers.
# The core must remain independent of FastAPI and HTTP-specific logic.
#
# Business logic and database access should NOT be implemented here.
from .models import UserCreate, UserResponse, UserUpdate
from .api import router