import hashlib
import json
from pathlib import Path

STATE_DIR = Path("./state")
STATE_DIR.mkdir(parents=True, exist_ok=True)
STATE_FILE = STATE_DIR / "state.json"



def load_state(state_file: str = "state/state.json"):
    path = Path(state_file)
    if not path.exists():
        return {"files_uploaded": []}
    with open(path, "r") as f:
        return json.load(f)

def save_state(state: dict, state_file: str = "state/state.json"):
    path = Path(state_file)
    path.parent.mkdir(parents=True, exist_ok=True) 
    with open(path, "w") as f:
        json.dump(state, f, indent=2)


def compute_hash(filepath):
    sha256 = hashlib.sha256()
    try:
        with open(filepath, "rb") as f:
            while chunk := f.read(8192):
                sha256.update(chunk)
        return sha256.hexdigest()
    except Exception as e:
        print(f"Error computing hash for {filepath}: {e}")
        return None
