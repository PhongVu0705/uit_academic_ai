"""Routes định nghĩa các endpoint cho chat"""
from fastapi import APIRouter, UploadFile, File
from app.schemas.chat import ChatRequest, ChatResponse, DocumentUploadResponse
from app.api.v1.controllers import chat_controller

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/", response_model=ChatResponse)
async def chat(req: ChatRequest):
    """Gửi tin nhắn chat"""
    return await chat_controller.send_message(req)


# @router.post("/upload-document", response_model=DocumentUploadResponse)
# async def upload_document(file: UploadFile = File(...)):
#     """Upload tài liệu (PDF, DOCX, TXT) để chatbot có thể trả lời dựa trên nội dung"""
#     return await chat_controller.upload_document(file)


# @router.delete("/clear-document")
# async def clear_document():
#     """Xóa context tài liệu hiện tại"""
#     return await chat_controller.clear_document()


# @router.get("/document-status")
# async def document_status():
#     """Kiểm tra trạng thái tài liệu hiện tại"""
#     return await chat_controller.get_document_status()


# @router.get("/uploaded-files")
# async def list_uploaded_files():
#     """Lấy danh sách các file đã upload"""
#     return await chat_controller.list_uploaded_files()
