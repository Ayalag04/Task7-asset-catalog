import typer
from watcher import watch_directory

app = typer.Typer(help="Asset Catalog Client CLI")

@app.command()
def watch(
    dir: str = typer.Option(".", help="Directory to watch"),
    state_file: str = typer.Option("state/state.json", help="Path to state file")
):
    """Watch a directory and detect new files"""
    watch_directory(dir, state_file)


if __name__ == "__main__":
    app()
