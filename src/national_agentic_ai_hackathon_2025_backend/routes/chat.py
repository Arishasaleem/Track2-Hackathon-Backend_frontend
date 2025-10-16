from fastapi import HTTPException, APIRouter
from national_agentic_ai_hackathon_2025_backend.context.coordinates import Coordinates
from national_agentic_ai_hackathon_2025_backend.schemas.user import User
from national_agentic_ai_hackathon_2025_backend.bot.web_bot import WebBot, DeviceStatus
from pydantic import BaseModel

class RequestType(BaseModel):
    user: User
    message: str
    status: DeviceStatus
    coordinates: Coordinates

# Initialize FastAPI app
chat_router = APIRouter()

@chat_router.post("/chat", response_model=str)
async def chat_endpoint(request: RequestType) -> str:
    """
    FastAPI endpoint to process chat messages.
    
    Accepts RequestType data containing user info, message, device status, and coordinates.
    Returns the response string from WebBot.execute_workflow.
    """
    try:
        # Initialize WebBot with device status
        web_bot = WebBot(status=request.status)
        
        # Execute workflow with user, message, and coordinates
        response = await web_bot.execute_workflow(
            user=request.user,
            message=request.message,
            coordinates=request.coordinates
        )
        
        # Return the response string
        return response
        
    except Exception as e:
        # Handle any errors and return HTTP 500
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat request: {str(e)}"
        )