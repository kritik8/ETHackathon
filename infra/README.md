# Infra — SurakshaNet

Docker + Google Kubernetes Engine (GKE)

## Overview
Manages all infrastructure for SurakshaNet:
- Local dev: `docker-compose.yml` at repo root spins up all services
- Production: GKE manifests in `/k8s/` for Google Cloud deployment

## Local Dev
```bash
docker-compose up --build
```

## GKE Deployment
See `/infra/k8s/` for manifests. Refer to CLAUDE.md §7 for full deploy steps.

## Owner
Ishan — `feature/infra`
