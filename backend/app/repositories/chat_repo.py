async def save_message(user_msg: str, bot_msg: str, session_id: str | None):
    # fake DB – sau thay bằng SQLAlchemy
    print("SAVE:", user_msg, bot_msg, session_id)