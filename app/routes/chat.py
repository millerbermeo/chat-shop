from fastapi import APIRouter, Request
from app.models.schemas import ChatRequest
from app.services.ai_service import process_message

router = APIRouter()

sessions = {}

@router.post("/chat")
async def chat(data: ChatRequest, request: Request):

    if data.user_id:
       user_id = data.user_id
    else:
        user_id = f"anon_{request.client.host}"
        
    if user_id not in sessions:
        sessions[user_id] = {}

    session = sessions[user_id]

    response = await process_message(data.message, session)

    return {
        "response": response,
        "user_id": user_id
    }