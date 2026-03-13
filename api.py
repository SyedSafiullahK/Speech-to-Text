from fastapi import FastAPI, UploadFile, File
import uuid
import os
from storage import save_audio

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload")
async def upload_audio(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    path = f"{UPLOAD_DIR}/{file_id}_{file.filename}"

    with open(path, "wb") as f:
        f.write(await file.read())

    save_audio(file_id, path)

    return {
        "message": "file uploaded",
        "file_id": file_id,
        "path": path
    }
