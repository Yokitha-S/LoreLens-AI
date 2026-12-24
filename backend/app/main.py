from fastapi import FastAPI

app = FastAPI(title="LoreLens AI")


@app.get("/")
def read_root() -> dict[str, str]:
    """Return a welcome message for the LoreLens AI backend."""
    return {"message": "Welcome to LoreLens AI"}


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return the running status of the backend service."""
    return {"status": "ok"}
