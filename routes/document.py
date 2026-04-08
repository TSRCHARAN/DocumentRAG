from fastapi import APIRouter, UploadFile, File
from services.rag_service import store_document

router = APIRouter()


@router.post("/upload-doc")
def upload_doc(file: UploadFile = File(...)):
    content = file.file.read().decode("utf-8")
    store_document(content)
    return {"message": "Document stored successfully"}