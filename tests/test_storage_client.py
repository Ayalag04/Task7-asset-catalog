from pathlib import Path
import sys
sys.path.append(str(Path(__file__).parent.parent / "client"))
from storage_client import compute_hash, save_state, load_state
import tempfile
import json

def test_compute_hash_same_file():
    with tempfile.NamedTemporaryFile("w", delete=False) as f:
        f.write("hello world")
        f_path = Path(f.name)
    h1 = compute_hash(f_path)
    h2 = compute_hash(f_path)
    print("Hash:", h1)
    print("Hash:", h2)
    assert h1 == h2

def test_save_and_load_state():
    tmp_state_file = Path(tempfile.gettempdir()) / "state_test.json"
    state = {"files_uploaded": [{"path": "file1.txt", "hash": "abc"}]}
    save_state(state, tmp_state_file)
    loaded_state = load_state(tmp_state_file)
    print("State loaded correctly:", loaded_state == state)
    assert loaded_state == state


