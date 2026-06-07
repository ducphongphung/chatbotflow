from unittest.mock import AsyncMock, patch
import pytest

def test_chat_empty_message(client):
    """
    Test gửi tin nhắn rỗng: API phải validate lỗi (Pydantic validation min_length=1 trả về 422)
    """
    response = client.post("/api/chat", json={"message": ""})
    assert response.status_code == 422

def test_chat_missing_field(client):
    """
    Test gửi request thiếu trường 'message': Trả về 422
    """
    response = client.post("/api/chat", json={})
    assert response.status_code == 422

@patch("app.routes.chat.llm_service.generate_response", new_callable=AsyncMock)
def test_chat_success(mock_generate, client):
    """
    Test luồng chat thành công bằng cách mock kết quả trả về của LLM Service
    """
    # Định nghĩa kết quả giả lập mong muốn
    mock_generate.return_value = "Xin chào! Tôi có thể hỗ trợ gì cho bạn?"
    
    # Gửi request kiểm thử
    response = client.post("/api/chat", json={"message": "Xin chào"})
    
    # Assertions
    assert response.status_code == 200
    assert response.json() == {"response": "Xin chào! Tôi có thể hỗ trợ gì cho bạn?"}
    mock_generate.assert_called_once_with("Xin chào")
