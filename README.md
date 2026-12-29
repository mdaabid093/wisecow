# Wisecow on Kubernetes with CI/CD and TLS

Wisecow is a small Bash web server that replies with a random quote from a cow. This repository containerises it, deploys it to Kubernetes, automates releases and secures it with HTTPS.

The application is from [nyrahul/wisecow](https://github.com/nyrahul/wisecow).

## Tools used

Docker, Kubernetes (Minikube), GitHub Actions, GitHub Container Registry, Argo CD, Traefik Ingress, Bash and Python.

## How CI/CD works

1. I push code to the `main` branch.
2. GitHub Actions builds the Docker image and pushes it to GitHub Container Registry.
3. The workflow writes the new image tag into `k8s/deployment.yaml`.
4. Argo CD sees the change and updates the pods.

## Repository structure

| Path | Purpose |
|---|---|
| `Dockerfile` | Builds the application image |
| `k8s/` | Deployment, Service and Ingress manifests |
| `.github/workflows/ci-cd.yaml` | CI/CD workflow |
| `argocd/application.yaml` | Argo CD application |
| `Problem_Statement_2/` | Health checker and log analyzer scripts |
| `screenshots/` | Proof of working output |
