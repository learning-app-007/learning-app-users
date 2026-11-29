# Imports--------------------------
from fastapi import FastAPI
from web.api import router
# ---------------------------------

app = FastAPI(
    title="Learning App - Users Service",
    description="Microservice for user profiles and preferences."
    )

### Initial pipeline, v1:
###     python -m venv .venv
###     .\.venv\Scripts\Activate.ps1
###     pip install -r requirements.txt
###     uvicorn main:app --reload --port 8000
###     Key stuff on: http://localhost:8000/docs

app.include_router(router)
