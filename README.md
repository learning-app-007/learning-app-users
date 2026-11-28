# Cloud-native personalized learning app users microservice repository

Python + FastAPI users microservice for the personalized learning app

Uses Python, FastAPI, Uvicorn, Docker


## Kubernetes deployment with Helm

For setup instructions, deployment commands, and local testing with KIND, see [Helm notes](helm/HELM.md).

## CI/CD

The service uses GitHub Actions for automated testing, Docker image publication and deployment to Azure Kubernetes Service (AKS).

The workflow is defined in `.github/workflows/ci-cd.yml`.

### Workflow

- **Pull requests to main:** Run API tests and validate Helm charts.
- **Pushes to main:** Run tests, build and publish the Docker image to Docker Hub, and automatically deploy to staging.
- **Manual workflow execution:** Deploy an existing Docker image to production.

Docker images are tagged using the Git commit SHA, following the build-once, deploy-many principle.

### Production deployment

1. Verify that the staging deployment has completed successfully.
2. Verify the application in the staging environment.
3. Navigate to Actions → CI/CD → Run workflow in GitHub.
4. Select the `main` branch and execute the workflow.

The production deployment reuses the previously published Docker image without rebuilding it.

### Configuration

The workflow uses the `staging` and `prod` GitHub environments and the following GitHub secrets:

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`
- `AZURE_CLIENT_ID`
- `AZURE_TENANT_ID`
- `AZURE_SUBSCRIPTION_ID`
- `AKS_RESOURCE_GROUP`
- `AKS_CLUSTER_NAME`

Azure authentication is performed using OpenID Connect (OIDC) and a managed identity.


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

- Local development: Vite forwards requests from `/api/users` to `http://127.0.0.1:8000`.
- Docker: Nginx forwards requests to `http://users:8000` through a shared Docker network.
- Kubernetes: Nginx forwards requests to the `users` ClusterIP Service at `http://users:8000`.
