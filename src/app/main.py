from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv

from app.api.routes import router

load_dotenv()
raw_origins = os.getenv("ALLOWED_ORIGINS", "")

app = FastAPI(
    title="Dynex — Mass-Spring Simulator API",
    version="0.1.0",
    description="Interactive scientific simulator backend (mass-spring-damper first).",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins = [
    origin.strip() for origin in raw_origins.split(",") if origin.strip()
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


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
