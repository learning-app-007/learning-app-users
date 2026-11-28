# Helm notes

Helm is a package manager for Kubernetes. It uses Helm Charts to organize, template, and manage Kubernetes resource configurations.

A Helm Chart contains templates for Kubernetes resources (Deployments, Services, ConfigMaps, etc.) and configurable values that are inserted into those templates.

Helm allows us to deploy the same application to different environments without duplicating Kubernetes YAML files.

## Info about `learning-app-users` Helm Chart

The chart defines a Deployment and a ClusterIP Service for the users microservice, including liveness and readiness probes using the `/health` endpoint.

### Configuration

- `values.yaml` – shared default configuration
- `values-dev.yaml` – local development (KIND)
- `values-staging.yaml` – staging environment (Azure)
- `values-prod.yaml` – production environment (Azure)

### Local deployment with KIND

```powershell
kind create cluster --name learning-app
docker build -t learning-app-users:local .
kind load docker-image learning-app-users:local --name learning-app
helm upgrade --install users ./helm -f helm/values-dev.yaml --namespace dev --create-namespace
```

### Validation and testing

```powershell
helm lint ./helm
helm template users ./helm -f helm/values-dev.yaml
kubectl get deployments,services,pods -n dev
kubectl port-forward svc/users 8000:8000 -n dev
```

API documentation: http://localhost:8000/docs

### Cloud deployment

Staging and production configurations are prepared. Container registry integration and automated deployment to Azure will be configured through CI/CD.