import uuid

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.request import AssistanceRequest
from app.models.user import User
from app.schemas.request import RequestCreate, RequestResponse
from app.routes.dependencies import get_current_user

router = APIRouter(prefix="/requests", tags=["Requests"])


@router.post("/", response_model=RequestResponse)
def create_request(
    request_data: RequestCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    new_request = AssistanceRequest(
        request_id=str(uuid.uuid4()),
        requester_id=current_user.user_id,
        category=request_data.category,
        title=request_data.title,
        description=request_data.description,
        address=request_data.address,
        urgency=request_data.urgency,
        status="pending"
    )

    try:
        db.add(new_request)
        db.commit()
        db.refresh(new_request)
        return new_request
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Could not save request"
        )


@router.get("/", response_model=list[RequestResponse])
def get_requests(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return (
        db.query(AssistanceRequest)
        .filter(AssistanceRequest.requester_id == current_user.user_id)
        .order_by(AssistanceRequest.created_at.desc())
        .all()
    )