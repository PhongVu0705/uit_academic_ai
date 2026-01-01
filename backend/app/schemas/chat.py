from pydantic import BaseModel
from typing import Optional

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    use_document: Optional[bool] = True

class ChatResponse(BaseModel):
    reply: str

class DocumentInfo(BaseModel):
    filename: str
    file_type: str
    character_count: int
    word_count: int
    preview: str

class DocumentUploadResponse(BaseModel):
    status: str
    message: str
    document_info: Optional[DocumentInfo] = None