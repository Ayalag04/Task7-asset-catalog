from pathlib import Path
import pytest
from watcher import WatcherHandeler
from storage_client import load_state, save_state ,compute_hash

@pytest.fixture
def dummy_state_file(tmp_path):
    state_file = tmp_path / "state.json"
    save_state({"files_uploaded": []}, state_file)
    return state_file

def test_process_new_file(monkeypatch, tmp_path, dummy_state_file):
    new_file = tmp_path / "file1.txt"
    new_file.write_text("hello")

    def mock_upload(file_path,updated):
        return True
    monkeypatch.setattr("watcher.upload_to_server", mock_upload)

    handler = WatcherHandeler(dummy_state_file, tmp_path)

    handler.process(new_file, updated=False)

    state = load_state(dummy_state_file)
    assert any(f["path"] == str(new_file) for f in state["files_uploaded"])

def test_process_existing_file(monkeypatch, tmp_path, dummy_state_file):
    existing_file = tmp_path / "file2.txt"
    existing_file.write_text("world")

    monkeypatch.setattr("watcher.upload_to_server", lambda file_path, updated: True)

    save_state({"files_uploaded": [{"path": str(existing_file), "hash": "dummyhash"}]}, dummy_state_file)
    handler = WatcherHandeler(dummy_state_file, tmp_path)

    handler.process(existing_file, updated=True)

    state = load_state(dummy_state_file)
    
    paths_in_state = [f["path"] for f in state["files_uploaded"]]
    assert str(existing_file) in paths_in_state

    hashes = [f["hash"] for f in state["files_uploaded"] if f["path"] == str(existing_file)]
    assert hashes[-1] == compute_hash(existing_file)

def test_two_clients_same_file(monkeypatch, tmp_path, dummy_state_file):
    shared_file = tmp_path / "shared.txt"
    shared_file.write_text("hello from client 1")

    uploads_called = []

    def mock_upload(file_path, updated=False):
        uploads_called.append(file_path.name)
        return True

    monkeypatch.setattr("watcher.upload_to_server", mock_upload)

    # Client 1
    client1 = WatcherHandeler(dummy_state_file, tmp_path)
    client1.process(shared_file, updated=False)

    state_after_client1 = load_state(dummy_state_file)
    assert any(f["path"] == str(shared_file) for f in state_after_client1["files_uploaded"])
    assert "shared.txt" in uploads_called

    
    client2 = WatcherHandeler(dummy_state_file, tmp_path)
    uploads_called.clear()
    client2.process(shared_file, updated=False)

    assert "shared.txt" not in uploads_called

    final_state = load_state(dummy_state_file)
    paths = [f["path"] for f in final_state["files_uploaded"]]
    assert paths.count(str(shared_file)) == 1
