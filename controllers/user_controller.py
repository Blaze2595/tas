from fastapi import APIRouter
import services.user_service as userService

router = APIRouter(
    prefix="/users",
    tags=["users"],
)

@router.get("/")
def get_all_users():
    return userService.get_users()