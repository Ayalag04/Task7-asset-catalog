from fastapi import FastAPI,UploadFile,File
from storage_manager import save_file
import os

app=FastAPI()

UPLOAD_FOLDER = 'uploaded_files'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    result = await save_file(file, folder="uploaded_files")
    return result

async def upload(file: UploadFile = File(...)):
    result = await save_file(file, UPLOAD_FOLDER)
    return result