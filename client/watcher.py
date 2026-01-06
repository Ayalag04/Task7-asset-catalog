import time
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from upload_client import upload_to_server  
from storage_client import load_state, save_state, compute_hash

class WatcherHandeler(FileSystemEventHandler):
    def __init__(self, state_file: str, folder: Path):
        self.folder = folder
        self.state_file = state_file
        self.state = load_state(state_file)
        self.known_hashes = {f["hash"] for f in self.state["files_uploaded"]}

    def process(self, file_path: Path,updated: bool):
        print("process called:", file_path.name, "updated=", updated)
        file_hash = compute_hash(file_path)
        if file_hash is None:
                return
        if file_hash in self.known_hashes and not updated:            
            print("Skipping already known file")
            return
                
        success = upload_to_server(file_path, updated=updated)
        if success:
           self.state["files_uploaded"].append({
              "path": str(file_path),
              "hash": file_hash
        })
        save_state(self.state, self.state_file)
        self.known_hashes.add(file_hash)
          
                
                
    def on_created(self, event):
        print("on_created fired")
        if not event.is_directory:
           self.process(Path(event.src_path), updated=False)

    def on_modified(self, event):
        if not event.is_directory:
           self.process(Path(event.src_path), updated=True)


def watch_directory(folder_path: str, state_file: str):
    folder = Path(folder_path)
    event_handler = WatcherHandeler(state_file, folder)
    observer = Observer()
    observer.schedule(event_handler, path=str(folder), recursive=False)
    observer.start()
    print(f"Watching folder: {folder.resolve()}")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

