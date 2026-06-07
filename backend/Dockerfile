FROM python:3.11-slim

# Thiết lập thư mục làm việc trong container
WORKDIR /app

# Đặt biến môi trường tối ưu cho Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app/backend

# Copy requirements.txt trước để tối ưu hóa cache Docker layer
COPY backend/requirements.txt /app/backend/requirements.txt

# Cài đặt thư viện Python
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r /app/backend/requirements.txt

# Sao chép mã nguồn backend
COPY backend/app /app/backend/app

# Sao chép thư mục frontend để FastAPI phục vụ file tĩnh
COPY frontend /app/frontend

# Mở port 8000
EXPOSE 8000

# Khởi chạy ứng dụng
CMD ["python", "backend/app/main.py"]
