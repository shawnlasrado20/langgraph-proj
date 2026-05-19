from fastapi import APIRouter
from app.models import ModerateRequest, ModerateResponse
from app.services.moderator import app as moderator_app

router = APIRouter()


@router.get("/")
def health_check():
    return {"message": "Welcome to langgraph-app"}


# Add your endpoints here
@router.post("/moderate", response_model=ModerateResponse)
def moderate(request: ModerateRequest):
    initial_state = {"text": request.text}
    response = moderator_app.invoke(initial_state)
    return response
