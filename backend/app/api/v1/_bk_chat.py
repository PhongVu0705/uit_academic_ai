# from fastapi import APIRouter, UploadFile, File, HTTPException
# from app.schemas.chat import ChatRequest, ChatResponse, DocumentUploadResponse, DocumentInfo
# from app.services.chat_service import chat_with_bot, get_document_context
# from app.services.document_service import process_document, clear_document_context, get_uploaded_files, UPLOAD_DIR
# import os

# router = APIRouter(prefix="/chat", tags=["Chat"])

# @router.post("/", response_model=ChatResponse)
# async def chat(req: ChatRequest):
#     """Gửi tin nhắn chat"""
#     reply = await chat_with_bot(req.message, req.session_id, req.use_document)
#     return {"reply": reply}

# @router.post("/upload-document", response_model=DocumentUploadResponse)
# async def upload_document(file: UploadFile = File(...)):
#     """
#     Upload tài liệu (PDF, DOCX, TXT) để chatbot có thể trả lời dựa trên nội dung
#     """
#     try:
#         # Kiểm tra định dạng file
#         allowed_extensions = ['pdf', 'docx', 'doc', 'txt']
#         file_extension = file.filename.split('.')[-1].lower()
        
#         if file_extension not in allowed_extensions:
#             raise HTTPException(
#                 status_code=400, 
#                 detail=f"Định dạng file không được hỗ trợ. Chỉ chấp nhận: {', '.join(allowed_extensions)}"
#             )
        
#         # Lưu file
#         file_path = UPLOAD_DIR / file.filename
#         with open(file_path, "wb") as f:
#             content = await file.read()
#             f.write(content)
        
#         # Xử lý tài liệu
#         doc_info = await process_document(str(file_path), file.filename)
        
#         return DocumentUploadResponse(
#             status="success",
#             message=f"Tài liệu '{file.filename}' đã được upload và xử lý thành công",
#             document_info=DocumentInfo(**doc_info)
#         )
        
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))

# @router.delete("/clear-document")
# async def clear_document():
#     """Xóa context tài liệu hiện tại"""
#     clear_document_context()
#     return {"status": "success", "message": "Đã xóa context tài liệu"}

# @router.get("/document-status")
# async def document_status():
#     """Kiểm tra trạng thái tài liệu hiện tại"""
#     context = get_document_context()
#     has_document = bool(context)
    
#     return {
#         "has_document": has_document,
#         "character_count": len(context) if has_document else 0,
#         "preview": context[:200] + "..." if len(context) > 200 else context
#     }

# @router.get("/uploaded-files")
# async def list_uploaded_files():
#     """Lấy danh sách các file đã upload"""
#     files = get_uploaded_files()
#     return {"files": files}