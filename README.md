# AI Chatbot Repository

Đây là một dự án AI Chatbot đơn giản, bao quát toàn bộ quy trình phát triển từ mã nguồn, Dockerization, kiểm thử (CI/CD) cho tới vận hành dịch vụ (FastAPI + Giao diện Web).

---

## 🌟 Tính năng chính

- **UI Hiện đại (Glassmorphism)**: Giao diện tối mượt mà, bong bẩy, thân thiện với người dùng.
- **FastAPI Backend**: Phục vụ API chat nhanh chóng, tích hợp Google Gemini API.
- **Docker Ready**: Chạy toàn bộ ứng dụng thông qua Docker & Docker Compose chỉ với một lệnh duy nhất.
- **CI/CD Pipeline**: Tự động linting (Ruff), testing (Pytest) trước khi deploy bằng GitHub Actions.

---

## 🚀 Hướng dẫn chạy nhanh (Quick Start)

### Yêu cầu hệ thống
- Python 3.10+ hoặc Docker.
- Gemini API Key từ [Google AI Studio](https://aistudio.google.com/).

### Chạy trực tiếp trên máy local

1. **Clone repository và di chuyển vào thư mục dự án**:
   ```bash
   git clone <repo-url>
   cd chatbot
   ```

2. **Sao chép cấu hình env và điền API Key**:
   ```bash
   cp .env.example .env
   # Mở file .env và điền GEMINI_API_KEY của bạn
   ```

3. **Tạo môi trường ảo và cài đặt thư viện**:
   ```bash
   python -m venv venv
   # Trên Windows:
   venv\Scripts\activate
   # Trên macOS/Linux:
   source venv/bin/activate

   pip install -r backend/requirements.txt
   ```

4. **Chạy server phát triển**:
   ```bash
   python backend/app/main.py
   ```
   Sau đó truy cập giao diện chat tại: `http://localhost:8000`.

### Chạy bằng Docker Compose
Nếu máy bạn đã cài Docker và Docker Compose:
```bash
docker-compose up --build
```
Truy cập `http://localhost:8000` để bắt đầu trò chuyện.

---

## 🧪 Kiểm thử (Testing)
Chạy bộ kiểm thử tự động bằng `pytest`:
```bash
pytest backend/
```

---

## 🛠️ Quy trình phát triển (Git Workflow)
Dự án áp dụng mô hình Git Feature Branching và chuẩn đặt tên commit Conventional Commits:
- `feat`: Tính năng mới
- `fix`: Sửa lỗi
- `docs`: Tài liệu hướng dẫn
- `ci`: Cấu hình Github Actions
