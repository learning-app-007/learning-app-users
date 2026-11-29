from fastapi import APIRouter, HTTPException
from web.models import UserResponse, UserCreate, UserUpdate
from datetime import datetime, timezone

router = APIRouter()


users: dict[int, UserResponse] = {
    1: UserResponse(
        id=1,
        name="Test User",
        interests=["Python", "Cloud Computing"],
        learning_goals=["Beer"],
        created_at=datetime.now(timezone.utc)
    )
}

@router.get("/health")
def health():
    return {"status": "ok"}


@router.get("/api/users/me", response_model=UserResponse)
def get_current_user():
    return users[1]


@router.get("/api/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    if user_id not in users:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return users[user_id]


@router.post("/api/users", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate):
    # TODO: Insert user into PostgreSQL
    raise HTTPException(status_code=501, detail="Not implemented")


@router.patch("/api/users/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate):
    # TODO: Update user in PostgreSQL
    raise HTTPException(status_code=501, detail="Not implemented")


@router.delete("/api/users/{user_id}", status_code=204)
def delete_user(user_id: int):
    # TODO: Delete user from PostgreSQL
    raise HTTPException(status_code=501, detail="Not implemented")

