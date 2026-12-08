# MSIT 3404 DevOps Project

This project runs an Nginx frontend and a Python Flask backend as
separate Docker containers. The frontend displays a sunset image and
the Kubernetes deployment settings. The Flask backend independently
serves a JPG from its static directory.

## Project files

| Path | Purpose |
| --- | --- |
| `frontend/index.html` | Nginx homepage |
| `frontend/sunset.jpg` | Sunset image displayed on the homepage |
| `frontend/Dockerfile` | Builds the Nginx frontend image |
| `backend/app.py` | Flask application |
| `backend/requirements.txt` | Python dependencies |
| `backend/static/project.jpg` | JPG served by Flask |
| `backend/Dockerfile` | Builds the Flask backend image |
| `node.yaml` | Defines the `myapp-service` NodePort Service |

## Build and test locally with Docker

From the repository root, with Docker Desktop running:

```sh
docker build -t msit3404-frontend:local ./frontend
docker build -t msit3404-backend:local ./backend

docker run --rm -d --name msit3404-frontend-demo \
  -p 127.0.0.1:8080:80 msit3404-frontend:local

docker run --rm -d --name msit3404-backend-demo \
  -p 127.0.0.1:5001:5000 msit3404-backend:local
```

Open `http://127.0.0.1:8080` for the Nginx homepage and
`http://127.0.0.1:5001` for the Flask page with its JPG. These commands
assume ports 8080 and 5001 are free.

## Deploy on Minikube

The following commands use the images published to Docker Hub.
Run them from the repository root on a Minikube cluster where the
`backend` and `frontend` deployments do not already exist.

```sh
minikube start --driver=docker

kubectl --context=minikube create deployment backend \
  --image=teju11032004/msit3404-backend:latest --replicas=3

kubectl --context=minikube create deployment frontend \
  --image=teju11032004/msit3404-frontend:polished --replicas=4

kubectl --context=minikube rollout status deployment/backend
kubectl --context=minikube rollout status deployment/frontend
kubectl --context=minikube get deployments backend frontend
kubectl --context=minikube get pods -l app=frontend --show-labels
kubectl --context=minikube apply -f node.yaml
```

Copy the name of one running frontend pod from the output. Replace
`FRONTEND_POD_NAME` with that name before running the label command.

```sh
kubectl --context=minikube label pod FRONTEND_POD_NAME run=testp
kubectl --context=minikube get svc myapp-service
kubectl --context=minikube describe svc myapp-service
minikube service myapp-service --url
```

The Service uses NodePort `30002` and selects the frontend pod labeled
`run=testp`. Its endpoint should match that pod's IP on port `80`.
Open the URL printed by Minikube. On macOS with the Docker driver,
leave the Terminal command running while testing the page.
