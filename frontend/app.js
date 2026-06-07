document.addEventListener("DOMContentLoaded", () => {
    const chatForm = document.getElementById("chat-form");
    const userInput = document.getElementById("user-input");
    const sendBtn = document.getElementById("send-btn");
    const chatMessages = document.getElementById("chat-messages");
    const clearBtn = document.getElementById("clear-btn");

    // Tự động điều chỉnh chiều cao của textarea theo nội dung nhập vào
    userInput.addEventListener("input", () => {
        userInput.style.height = "auto";
        userInput.style.height = `${Math.min(userInput.scrollHeight - 16, 120)}px`;
        
        // Kích hoạt/Vô hiệu hóa nút gửi
        sendBtn.disabled = userInput.value.trim().length === 0;
    });

    // Lắng nghe sự kiện phím tắt (Nhấn Enter để gửi, Shift + Enter để xuống dòng)
    userInput.addEventListener("keydown", (e) => {
        if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            if (userInput.value.trim().length > 0) {
                chatForm.dispatchEvent(new Event("submit"));
            }
        }
    });

    // Format các cú pháp Markdown đơn giản sang HTML (XSS safe)
    function formatMessage(text) {
        if (!text) return "";
        
        // Escape HTML để ngăn chặn lỗ hổng XSS
        let safeText = text
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;");

        // Format khối code có dấu ```
        safeText = safeText.replace(/```(?:[a-zA-Z]*\n)?([\s\S]*?)```/g, '<pre><code>$1</code></pre>');

        // Format code inline dạng `code`
        safeText = safeText.replace(/`([^`]+)`/g, '<code>$1</code>');

        // Format in đậm dạng **text**
        safeText = safeText.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');

        // Chuyển ký tự xuống dòng sang thẻ <br>
        safeText = safeText.replace(/\n/g, '<br>');

        return safeText;
    }

    // Cuộn xuống tin nhắn mới nhất
    function scrollToBottom() {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    // Thêm tin nhắn mới vào khung chat
    function appendMessage(sender, text, isMarkdown = false) {
        const messageDiv = document.createElement("div");
        messageDiv.classList.add("message", `${sender}-message`);

        const avatarDiv = document.createElement("div");
        avatarDiv.classList.add("message-avatar");
        
        // Dùng Lucide icons tương ứng với sender
        const iconName = sender === "bot" ? "bot" : "user";
        avatarDiv.innerHTML = `<i data-lucide="${iconName}"></i>`;

        const contentDiv = document.createElement("div");
        contentDiv.classList.add("message-content");
        contentDiv.innerHTML = isMarkdown ? formatMessage(text) : `<p>${text}</p>`;

        messageDiv.appendChild(avatarDiv);
        messageDiv.appendChild(contentDiv);
        chatMessages.appendChild(messageDiv);
        
        // Khởi tạo icon mới thêm vào DOM
        lucide.createIcons();
        scrollToBottom();
        
        return messageDiv;
    }

    // Hiển thị trạng thái đang xử lý (Typing Indicator)
    function showTypingIndicator() {
        const indicatorDiv = document.createElement("div");
        indicatorDiv.classList.add("message", "bot-message", "typing-container");
        indicatorDiv.id = "typing-indicator-wrapper";

        const avatarDiv = document.createElement("div");
        avatarDiv.classList.add("message-avatar");
        avatarDiv.innerHTML = `<i data-lucide="bot"></i>`;

        const contentDiv = document.createElement("div");
        contentDiv.classList.add("message-content");
        contentDiv.innerHTML = `
            <div class="typing-indicator">
                <span class="typing-dot"></span>
                <span class="typing-dot"></span>
                <span class="typing-dot"></span>
            </div>
        `;

        indicatorDiv.appendChild(avatarDiv);
        indicatorDiv.appendChild(contentDiv);
        chatMessages.appendChild(indicatorDiv);
        
        lucide.createIcons();
        scrollToBottom();
    }

    // Xóa trạng thái đang xử lý
    function removeTypingIndicator() {
        const indicator = document.getElementById("typing-indicator-wrapper");
        if (indicator) {
            indicator.remove();
        }
    }

    // Xử lý sự kiện submit form chat
    chatForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        
        const message = userInput.value.trim();
        if (!message) return;

        // Reset ô nhập liệu
        userInput.value = "";
        userInput.style.height = "auto";
        sendBtn.disabled = true;

        // Thêm tin nhắn của User vào khung chat
        appendMessage("user", message, false);

        // Hiển thị hiệu ứng AI đang suy nghĩ
        showTypingIndicator();

        try {
            const response = await fetch("/api/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ message: message })
            });

            removeTypingIndicator();

            if (!response.ok) {
                const errData = await response.json();
                appendMessage("bot", `❌ Lỗi: ${errData.detail || "Không thể kết nối server."}`, false);
                return;
            }

            const data = await response.json();
            // Thêm phản hồi của Bot vào khung chat dưới dạng Markdown format
            appendMessage("bot", data.response, true);

        } catch (error) {
            removeTypingIndicator();
            appendMessage("bot", "❌ Lỗi kết nối hệ thống. Vui lòng kiểm tra xem Backend server đã chạy chưa.", false);
            console.error("Fetch error:", error);
        }
    });

    // Xóa lịch sử chat
    clearBtn.addEventListener("click", () => {
        if (confirm("Bạn có chắc chắn muốn xóa toàn bộ lịch sử chat không?")) {
            // Giữ lại tin nhắn chào mừng mặc định
            chatMessages.innerHTML = `
                <div class="message bot-message">
                    <div class="message-avatar">
                        <i data-lucide="bot"></i>
                    </div>
                    <div class="message-content">
                        <p>Xin chào! Tôi là trợ lý AI thông minh sử dụng Gemini. Bạn cần tôi giúp gì hôm nay?</p>
                    </div>
                </div>
            `;
            lucide.createIcons();
        }
    });
});
