from db.models import ChatHistory

def save_chat(db, session_id, user, ai):
    chat = ChatHistory(session_id=session_id, user=user, ai=ai)
    db.add(chat)
    db.commit()


def get_history(db, session_id):
    return db.query(ChatHistory)\
        .filter(ChatHistory.session_id == session_id)\
        .order_by(ChatHistory.id.desc())\
        .limit(5)\
        .all()[::-1]