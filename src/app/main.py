from fastapi import FastAPI

app = FastAPI(
    title="Lightweight interactive scientific/engineering simulator API", version="0.1.0")


@app.get("/health")
def health():
    return {"status": "ok"}


def main() -> None:
    print("I am up and running! Special thanks to Grok!")


if __name__ == "__main__":
    main()


# python -m venv venv  - Creates virtual environment
# .\venv\Scripts\Activate.ps1 - Activates virtual environment
# python -m src.app.main  - Starts the app

# IMPORTANT!!!
# How you launch the server matters for imports. Typical pattern:
# from the project root, with src layout
# uvicorn app.main:app --reload --app-dir src
