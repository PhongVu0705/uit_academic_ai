import google.generativeai as genai
from app.core.config import GEMINI_API_KEY
from app.repositories.chat_repo import save_message
import os
from pathlib import Path
import PyPDF2

# Khởi tạo Gemini
genai.configure(api_key=GEMINI_API_KEY)

# Lưu trữ context tài liệu
_document_context = ""

def set_document_context(context: str):
    """Cập nhật context từ tài liệu"""
    global _document_context
    _document_context = context

def get_document_context() -> str:
    """Lấy context hiện tại"""
    return _document_context

# Tự động nạp tài liệu PDF mặc định khi khởi động server
def _load_default_document():
    pdf_path = Path("uploads/test.pdf")
    if pdf_path.exists():
        try:
            text = ""
            with open(pdf_path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
            set_document_context(text)
            print(f"[INFO] Đã nạp context từ {pdf_path} ({len(text)} ký tự)")
        except Exception as e:
            print(f"[ERROR] Không thể nạp context từ {pdf_path}: {e}")
    else:
        print(f"[WARN] Không tìm thấy file tài liệu mặc định: {pdf_path}")

_load_default_document()

def set_document_context(context: str):
    """Cập nhật context từ tài liệu"""
    global _document_context
    _document_context = context

def get_document_context() -> str:
    """Lấy context hiện tại"""
    return _document_context

async def chat_with_bot(message: str, session_id: str | None, use_document: bool = True):
    """
    Chat với bot sử dụng Google Gemini
    
    Args:
        message: Tin nhắn từ user
        session_id: ID phiên chat
        use_document: Có sử dụng context từ tài liệu không
    """
    try:
        # Bắt buộc phải có context tài liệu
        if not _document_context:
            return "Vui lòng upload tài liệu trước khi hỏi."
        # Luôn tạo prompt với context tài liệu
        prompt = f"""Bạn là một trợ lý AI thông minh. Hãy trả lời câu hỏi dựa trên thông tin trong tài liệu được cung cấp.\n\nNội dung tài liệu:\n{_document_context}\n\nCâu hỏi của người dùng: {message}\n\nHướng dẫn:\n- Trả lời dựa trên thông tin trong tài liệu\n- Nếu thông tin không có trong tài liệu, hãy nói rõ điều đó\n- Trả lời bằng tiếng Việt, rõ ràng và súc tích\n"""
        # Gọi Gemini API
        model = genai.GenerativeModel('gemini-2.5-flash')
        response = model.generate_content(prompt)
        reply = response.text
        # Lưu lịch sử chat
        await save_message(message, reply, session_id)
        return reply
    except Exception as e:
        error_msg = f"Lỗi khi xử lý: {str(e)}"
        print(f"Error in chat_with_bot: {error_msg}")
        return f"Xin lỗi, đã có lỗi xảy ra: {error_msg}"