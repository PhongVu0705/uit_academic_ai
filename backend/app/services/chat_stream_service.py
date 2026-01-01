import asyncio

async def stream_chat_response(message: str, session_id: str):
    fake_reply = fake_ai(message)

    buffer = ""
    for token in fake_reply.split(" "):
        buffer += token + " "
        await asyncio.sleep(0.3)  # giả lập AI suy nghĩ
        yield buffer.strip()

def fake_ai(message: str):
    if "hello" in message.lower():
        return "Xin chào 👋 tôi là chatbot FastAPI"
    return f"Bot nhận được: {message}"
