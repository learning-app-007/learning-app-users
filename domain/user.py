from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class User:
    id: int
    name: str
    created_at: datetime
    interests: list[str] = field(default_factory=list)
    learning_goals: list[str] = field(default_factory=list)
