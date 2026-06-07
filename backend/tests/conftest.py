import os
import sys
import pytest
from fastapi.testclient import TestClient

# Đảm bảo pytest tìm thấy package app
current_dir = os.path.dirname(os.path.abspath(__file__))  # backend/tests
backend_dir = os.path.dirname(current_dir)                 # backend
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from app.main import app

@pytest.fixture(scope="module")
def client():
    """
    Fixture khởi tạo TestClient của FastAPI cho toàn bộ các file test
    """
    with TestClient(app) as test_client:
        yield test_client
