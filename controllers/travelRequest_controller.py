from fastapi import APIRouter, HTTPException, status
from models.travelrequest import travelRequestData
from services import travelRequest_service

router = APIRouter(
    prefix="/travelrequest",
    tags=["travelrequest"]
)

@router.post("/raiseTravelRequest")
def save_new_travelRequest(travelRequest: travelRequestData):
    try:
        travelRequest_service.save_new_travelRequest(travelRequest)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Error saving travel request"
            )