from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.services.chat_stream_service import stream_chat_response

router = APIRouter()

@router.websocket("/ws/chat/{session_id}")
async def chat_ws(ws: WebSocket, session_id: str):
    await ws.accept()
    try:
        while True:
            user_message = await ws.receive_text()

            async for chunk in stream_chat_response(user_message, session_id):
                await ws.send_text(chunk)

            await ws.send_text("[DONE]")
    except WebSocketDisconnect:
        print("Client disconnected")
