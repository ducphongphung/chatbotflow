import google.generativeai as genai
from app.config import settings

class LLMService:
    def __init__(self):
        self.api_key = settings.GEMINI_API_KEY
        self.initialized = False
        if self.api_key and self.api_key != "your_gemini_api_key_here":
            genai.configure(api_key=self.api_key)
            self.initialized = True

    async def generate_response(self, prompt: str) -> str:
        if not self.initialized:
            # Demo mode khi chưa điền API Key thực tế
            return (
                "⚠️ **[Demo Mode]** Cấu hình `GEMINI_API_KEY` chưa chính xác hoặc chưa được điền trong file `.env`. "
                f"Đây là câu trả lời mô phỏng cho câu hỏi: *\"{prompt}\"*."
            )
        
        try:
            # Sử dụng model gemini-1.5-flash (tốc độ cao và tối ưu cho hội thoại ngắn)
            model = genai.GenerativeModel(
                model_name="gemini-1.5-flash",
                generation_config={
                    "temperature": 0.7,
                    "max_output_tokens": 1024,
                }
            )
            
            # Gọi API bất đồng bộ (async) để không block event loop của FastAPI
            response = await model.generate_content_async(prompt)
            return response.text
        except Exception as e:
            return f"❌ Đã xảy ra lỗi khi kết nối với Gemini API: {str(e)}"

# Singleton instance
llm_service = LLMService()
