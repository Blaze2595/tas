from fastapi import APIRouter, HTTPException, status
import services.user_service as userService
from models.user import userRequestData

router = APIRouter(
    prefix="/users",
    tags=["users"],
)

@router.get("/")
def get_all_users():
    return userService.get_users()

@router.get("/isTravelUser")
def check_tas_user(username : str):
    return userService.check_tas_user(username)

@router.post("/addNewUser")
def add_new_user(user : userRequestData):
    try:
        return userService.add_new_user(user)
    except Exception:
        raise HTTPException( 
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error adding new user"
            )