import os
import sys
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

# Thêm thư mục backend vào sys.path để tránh lỗi ModuleNotFoundError khi chạy trực tiếp
current_dir = os.path.dirname(os.path.abspath(__file__))  # backend/app
backend_dir = os.path.dirname(current_dir)                 # backend
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from app.routes.chat import router as chat_router
from app.config import settings

# Khởi tạo ứng dụng FastAPI
app = FastAPI(
    title="AI Chatbot Service",
    description="Dịch vụ AI Chatbot đơn giản sử dụng FastAPI và Google Gemini API",
    version="1.0.0"
)

# Cấu hình CORS (Cho phép Frontend gọi API nếu chạy ở các port khác nhau khi phát triển)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Đăng ký các endpoints
app.include_router(chat_router)

# Xác định đường dẫn đến thư mục frontend tĩnh
root_dir = os.path.dirname(backend_dir)
frontend_path = os.path.join(root_dir, "frontend")

# Phục vụ (serve) file tĩnh nếu thư mục tồn tại
if os.path.exists(frontend_path):
    app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")
else:
    @app.get("/")
    async def fallback_endpoint():
        return {
            "status": "online",
            "message": "FastAPI Server đang chạy. Thư mục frontend chưa được khởi tạo."
        }

if __name__ == "__main__":
    # Chạy server thông qua uvicorn
    # Sử dụng reload=True khi phát triển ở local
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=(settings.APP_ENV == "local")
    )
