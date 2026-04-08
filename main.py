from fastapi import FastAPI
from db.init_db import init_db
from routes import chat, document

app = FastAPI()


@app.on_event("startup")
def startup():
    init_db()


app.include_router(chat.router)
app.include_router(document.router)