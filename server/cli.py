import typer
import uvicorn

app = typer.Typer()

@app.command()
def run(host: str = "127.0.0.1", port: int = 8000):
    """Run the FastAPI server"""
    uvicorn.run("server:app", host=host, port=port, reload=True)

if __name__ == "__main__":
    app()
