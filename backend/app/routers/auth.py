from fastapi import APIRouter

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
def login():
    # TODO: Replace this placeholder with JWT login and password validation.
    return {
        "access_token": "mock-token-not-for-production",
        "token_type": "bearer",
        "status": "todo",
    }


@router.get("/me")
def me():
    # TODO: Read current user from Authorization header.
    return {"id": 1, "name": "Mina", "email": "mina@example.com", "auth": "mock"}
