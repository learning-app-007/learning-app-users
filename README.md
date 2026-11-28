# Cloud-native personalized learning app users microservice repository

Python + FastAPI users microservice for the personalized learning app

Uses Python, FastAPI, Uvicorn, Docker


## Kubernetes deployment with Helm

Coming soon.


## Or simply run with Docker

```bash
docker build -t learning-app-users .
docker run --rm -p 8000:8000 learning-app-users
```

(straight to http://localhost:8000/docs)


### Step by step

- Docker uses a lightweight Python base image

- Docker installs dependencies from requirements.txt

- Docker copies the application source code into the image

- Uvicorn runs the FastAPI application on port 8000 inside the container

- Docker maps container port 8000 to localhost:8000


## Local development without Docker

Initial setup:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Start the application:

```powershell
.\.venv\Scripts\Activate.ps1
uvicorn main:app --reload --port 8000
```


## Available API endpoints

- `/health` — service health check

- `/api/users/me` — retrieve current user profile

- `/docs` — interactive API documentation (Swagger UI)


## Frontend integration

The frontend communicates with the users microservice through a reverse proxy.

During local development, Vite forwards requests from `/api/users` to `http://127.0.0.1:8000`.