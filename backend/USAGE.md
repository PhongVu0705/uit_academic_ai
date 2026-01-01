# Chatbot với Google Gemini - Hướng dẫn sử dụng

## Tính năng

- ✅ Chat với Google Gemini AI
- ✅ Upload tài liệu (PDF, DOCX, TXT)
- ✅ Trả lời câu hỏi dựa trên nội dung tài liệu
- ✅ Lưu lịch sử chat

## Cài đặt

### 1. Cài đặt dependencies

```bash
venv\Scripts\pip.exe install -r requirements.txt
```

### 2. Cấu hình API Key

Tạo file `.env` với nội dung:

```
GEMINI_API_KEY=your_api_key_here
```

### 3. Chạy server

```bash
venv\Scripts\uvicorn.exe app.main:app --reload
```

## API Endpoints

### 1. Chat cơ bản

**POST** `/api/v1/chat/`

```json
{
  "message": "Xin chào",
  "session_id": "user123",
  "use_document": true
}
```

### 2. Upload tài liệu

**POST** `/api/v1/chat/upload-document`

- Form-data với key `file`
- Hỗ trợ: PDF, DOCX, TXT

### 3. Kiểm tra trạng thái tài liệu

**GET** `/api/v1/chat/document-status`

### 4. Xóa context tài liệu

**DELETE** `/api/v1/chat/clear-document`

### 5. Danh sách files đã upload

**GET** `/api/v1/chat/uploaded-files`

### 6. Test kết nối Gemini

**GET** `/test-gemini`

## Swagger Documentation

Truy cập: [http://localhost:8000/docs](http://localhost:8000/docs)

## Lưu ý

- File upload tối đa: có thể cấu hình trong FastAPI
- Tài liệu được lưu trong thư mục `uploads/`
- Context tài liệu được lưu trong memory (reset khi restart server)
- Để persistent storage, cần implement database

```
backend/
├── app/
│   ├── main.py                  # Entry point, khởi tạo FastAPI app
│   ├── api/v1/                  # API endpoints (Controllers)
│   │   ├── chat.py              # Các endpoint chat & upload
│   │   └── health.py            # Health check
│   ├── core/                    # Cấu hình core
│   │   └── config.py            # Load biến môi trường (GEMINI_API_KEY)
│   ├── schemas/                 # Pydantic models (DTO)
│   │   └── chat.py              # ChatRequest, ChatResponse, DocumentInfo
│   ├── services/                # Business logic
│   │   ├── chat_service.py      # Xử lý chat với Gemini AI
│   │   └── document_service.py  # Xử lý upload & trích xuất tài liệu
│   └── repositories/            # Data access layer
│       └── chat_repo.py         # Lưu lịch sử chat (hiện tại là fake DB)
└── uploads/                     # Thư mục chứa file upload
```