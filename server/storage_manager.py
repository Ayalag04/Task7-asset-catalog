import os
import json
import hashlib
from datetime import datetime
from fastapi import HTTPException, UploadFile

METADATA_FILE = "metadata.json"
UPLOAD_FOLDER = "uploaded_files"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

if not os.path.exists(METADATA_FILE):
    with open(METADATA_FILE, "w") as f:
        json.dump([], f)

async def save_file(file: UploadFile, folder: str = UPLOAD_FOLDER):
    content = await file.read()

    file_hash = hashlib.sha256(content).hexdigest()

    with open(METADATA_FILE, "r") as f:
        metadata_list = json.load(f)

    for meta in metadata_list:
        if meta.get("hash") == file_hash:
            raise HTTPException(status_code=409, detail="File already exists")

    filepath = os.path.join(folder, file.filename)
    with open(filepath, "wb") as f:
        f.write(content)

    metadata = {
        "filename": file.filename,
        "hash": file_hash,
        "size": os.path.getsize(filepath),
        "upload_time": datetime.now().isoformat()
    }

    metadata_list.append(metadata)
    with open(METADATA_FILE, "w") as f:
        json.dump(metadata_list, f, indent=4)

    return metadata
