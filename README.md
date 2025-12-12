# Tech Job Tracker API

This project is a simple FastAPI backend for managing job applications. It allows you to record job opportunities (both local and remote), track your application status, and store notes and priority.

## Features

- Create, list, update and delete job entries via REST API.
- Track details such as title, company, location, application URL, status (`saved`, `applied`, `phone_screen`, `onsite`, `offer`, `rejected`), priority and notes.
- Data model defined with SQLModel (built on top of Pydantic and SQLAlchemy).
- Stores data in SQLite for local development; can be switched to PostgreSQL or other databases.
- Containerized with Docker and ready to deploy.
- Includes Kubernetes manifests to run the app in a k3d cluster (Deployment + Service).

## Getting Started

### Development

1. Clone this repository and change into the project directory:
   ```bash
   git clone https://github.com/jmac052002/tech-job-tracker-k8s.git
   cd tech-job-tracker-k8s
   ```
2. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the API locally:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
   ```
   Visit `http://localhost:8001/docs` to explore the OpenAPI documentation.

### Docker

Build and run the container:

```bash
docker build -t tech-job-tracker:local .
docker run --rm -p 8001:8001 tech-job-tracker:local
```

### Kubernetes

The `k8s/` directory contains sample manifests to deploy the app to a Kubernetes cluster. For example, with [k3d](https://k3d.io):

```bash
# create cluster
k3d cluster create job-tracker --servers 1 --agents 1 --port 8080:80@loadbalancer

# import image into k3d
docker tag tech-job-tracker:local tech-job-tracker:k8s
k3d image import tech-job-tracker:k8s -c job-tracker

# apply manifests
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml

# access the API (service exposed via LoadBalancer or NodePort)
kubectl port-forward svc/tech-job-tracker 8080:80
# visit http://localhost:8080/docs
```

## License

Specify an appropriate license here (e.g. MIT).
