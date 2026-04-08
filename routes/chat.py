from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from db.database import get_db
from models.schemas import Message
from services.ai_service import get_ai_response, get_embedding, hyde_generate
from services.rag_service import retrieve
from services.memory_service import save_chat, get_history

router = APIRouter()


@router.post("/ask-doc/{session_id}")
def ask_doc(session_id: str, msg: Message, db: Session = Depends(get_db)):
    try:
        print("👉 Question:", msg.text)

        hyde_text = hyde_generate(msg.text)
        print("👉 HYDE:", hyde_text[:200])

        query_emb = get_embedding(hyde_text)
        print("👉 Embedding size:", len(query_emb))

        chunks = retrieve(query_emb)
        print("👉 Retrieved chunks:", len(chunks))

        context = "\n".join(chunks)

        history = get_history(db, session_id)
        print("👉 History:", len(history))

        history_text = ""
        for chat in history:
            history_text += f"User: {chat.user}\nAI: {chat.ai}\n"

        prompt = f"""
        Conversation:
        {history_text}

        Context:
        {context}

        Question:
        {msg.text}
        """

        answer = get_ai_response([
            {"role": "user", "content": prompt}
        ])

        print("👉 Answer generated")

        save_chat(db, session_id, msg.text, answer)

        return {"answer": answer}

    except Exception as e:
        print("❌ ERROR:", str(e))
        raise HTTPException(status_code=500, detail=str(e))