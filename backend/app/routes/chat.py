from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from app.services.llm import llm_service

router = APIRouter(prefix="/api", tags=["Chat"])

class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description="Nội dung tin nhắn từ người dùng")

class ChatResponse(BaseModel):
    response: str = Field(..., description="Câu trả lời từ AI Chatbot")

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    # Loại bỏ khoảng trắng thừa ở đầu/cuối
    clean_message = request.message.strip()
    if not clean_message:
        raise HTTPException(status_code=400, detail="Tin nhắn không được để trống")
    
    # Gửi tin nhắn đến service xử lý và nhận phản hồi
    response_text = await llm_service.generate_response(clean_message)
    return ChatResponse(response=response_text)
