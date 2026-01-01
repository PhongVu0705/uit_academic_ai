"""Controller xử lý logic cho chat endpoints"""
from fastapi import UploadFile, HTTPException
from app.schemas.chat import ChatRequest, ChatResponse, DocumentUploadResponse, DocumentInfo
from app.services.chat_service import chat_with_bot, get_document_context
from app.services.document_service import process_document, clear_document_context, get_uploaded_files, UPLOAD_DIR


# Định dạng file được phép upload
ALLOWED_EXTENSIONS = ['pdf', 'docx', 'doc', 'txt']


async def send_message(req: ChatRequest) -> ChatResponse:
    """Xử lý gửi tin nhắn chat"""
    reply = await chat_with_bot(req.message, req.session_id, req.use_document)
    return ChatResponse(reply=reply)


async def upload_document(file: UploadFile) -> DocumentUploadResponse:
    """Xử lý upload tài liệu"""
    try:
        # Kiểm tra định dạng file
        file_extension = file.filename.split('.')[-1].lower()
        
        if file_extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400, 
                detail=f"Định dạng file không được hỗ trợ. Chỉ chấp nhận: {', '.join(ALLOWED_EXTENSIONS)}"
            )
        
        # Lưu file
        file_path = UPLOAD_DIR / file.filename
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Xử lý tài liệu
        doc_info = await process_document(str(file_path), file.filename)
        
        return DocumentUploadResponse(
            status="success",
            message=f"Tài liệu '{file.filename}' đã được upload và xử lý thành công",
            document_info=DocumentInfo(**doc_info)
        )
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


async def clear_document() -> dict:
    """Xóa context tài liệu hiện tại"""
    clear_document_context()
    return {"status": "success", "message": "Đã xóa context tài liệu"}


async def get_document_status() -> dict:
    """Kiểm tra trạng thái tài liệu hiện tại"""
    context = get_document_context()
    has_document = bool(context)
    
    return {
        "has_document": has_document,
        "character_count": len(context) if has_document else 0,
        "preview": context[:200] + "..." if len(context) > 200 else context
    }


async def list_uploaded_files() -> dict:
    """Lấy danh sách các file đã upload"""
    files = get_uploaded_files()
    return {"files": files}
