import requests
from pathlib import Path

SERVER_URL = "http://127.0.0.1:8000/upload"

def upload_to_server(file_path: Path, updated: bool = False) -> bool:
    try:
        with open(file_path, "rb") as f:
            files = {"file": (file_path.name, f)}
            response = requests.post(SERVER_URL, files=files)

        if response.status_code == 200:
            if updated:
                print(f"Updated {file_path.name} successfully!")
            else:
                print(f"Uploaded {file_path.name} successfully!")
            return True
        else:
            print(f"Upload failed for {file_path.name}: {response.status_code}")
            return False

    except Exception as e:
        print(f"Error uploading {file_path.name}: {e}")
        return False
