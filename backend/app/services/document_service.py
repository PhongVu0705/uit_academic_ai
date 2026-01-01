"""Service xử lý tài liệu và upload files"""
import os
from pathlib import Path
from typing import Optional
import PyPDF2
import docx
from app.services.chat_service import set_document_context

# Thư mục lưu tài liệu
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

def extract_text_from_pdf(file_path: str) -> str:
    """Trích xuất text từ file PDF"""
    text = ""
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
    except Exception as e:
        raise Exception(f"Lỗi khi đọc PDF: {str(e)}")
    return text

def extract_text_from_docx(file_path: str) -> str:
    """Trích xuất text từ file DOCX"""
    try:
        doc = docx.Document(file_path)
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
    except Exception as e:
        raise Exception(f"Lỗi khi đọc DOCX: {str(e)}")
    return text

def extract_text_from_txt(file_path: str) -> str:
    """Đọc text từ file TXT"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
    except Exception as e:
        raise Exception(f"Lỗi khi đọc TXT: {str(e)}")
    return text

async def process_document(file_path: str, filename: str) -> dict:
    """
    Xử lý tài liệu upload và trích xuất nội dung
    
    Returns:
        dict với thông tin về tài liệu và số ký tự
    """
    # Xác định loại file
    extension = filename.lower().split('.')[-1]
    
    # Trích xuất text dựa trên loại file
    if extension == 'pdf':
        text = extract_text_from_pdf(file_path)
    elif extension in ['docx', 'doc']:
        text = extract_text_from_docx(file_path)
    elif extension == 'txt':
        text = extract_text_from_txt(file_path)
    else:
        raise Exception(f"Định dạng file không được hỗ trợ: {extension}")
    
    # Lưu context vào memory
    set_document_context(text)
    
    return {
        "filename": filename,
        "file_type": extension,
        "character_count": len(text),
        "word_count": len(text.split()),
        "preview": text[:500] + "..." if len(text) > 500 else text
    }

def clear_document_context():
    """Xóa context tài liệu"""
    set_document_context("")

def get_uploaded_files() -> list:
    """Lấy danh sách files đã upload"""
    files = []
    for file_path in UPLOAD_DIR.iterdir():
        if file_path.is_file():
            files.append({
                "filename": file_path.name,
                "size": file_path.stat().st_size,
                "modified": file_path.stat().st_mtime
            })
    return files
