# MSIT 3404 DevOps Project

I built this project to practice taking a small web app from my Mac to a local Kubernetes cluster. The project has two parts: an Nginx homepage and a Python Flask app. The homepage shows a sunset photo and a short summary of the deployment. Flask runs in its own container and displays a JPG from its `static` folder.

I tested both containers locally with Docker before deploying them on Minikube. The final setup runs four frontend replicas and three backend replicas.

## What’s in the repository

- `frontend/` contains `index.html`, `sunset.jpg`, and the Nginx Dockerfile.
- `backend/` contains `app.py`, `requirements.txt`, `static/project.jpg`, and the Flask Dockerfile.
- `node.yaml` defines the `myapp-service` NodePort Service for the frontend.

## Run it locally with Docker

Start Docker Desktop. From the project folder, build both images:

```bash
docker build -t msit3404-frontend:local ./frontend
docker build -t msit3404-backend:local ./backend
```

Start one container for each app:

```bash
docker run --rm -d --name msit3404-frontend-demo \
  -p 127.0.0.1:8080:80 msit3404-frontend:local

docker run --rm -d --name msit3404-backend-demo \
  -p 127.0.0.1:5001:5000 msit3404-backend:local
```

Open the [Nginx homepage](http://127.0.0.1:8081) to see the sunset and three deployment cards. Open the [Flask page](http://127.0.0.1:5001) to see the greeting and the JPG served by Flask. Both links work on the computer running the containers. Make sure ports `8081` and `5001` are free before starting them.

## Run it on Minikube

These commands use the images I published to Docker Hub. Run them from the project folder on a Minikube cluster where the `frontend` and `backend` deployments haven’t been created yet.

```bash
minikube start --driver=docker

kubectl --context=minikube create deployment backend \
  --image=teju11032004/msit3404-backend:latest --replicas=3

kubectl --context=minikube create deployment frontend \
  --image=teju11032004/msit3404-frontend:polished --replicas=4

kubectl --context=minikube rollout status deployment/backend
kubectl --context=minikube rollout status deployment/frontend
kubectl --context=minikube get deployments backend frontend
kubectl --context=minikube apply -f node.yaml
kubectl --context=minikube get pods -l app=frontend --show-labels
```

Copy the name of one running frontend pod and replace `FRONTEND_POD_NAME` below. For this assignment, the deployment runs four frontend pods and the Service uses the `run=testp` label to select the one I tagged.

```bash
kubectl --context=minikube label pod FRONTEND_POD_NAME run=testp
kubectl --context=minikube get svc myapp-service
kubectl --context=minikube describe svc myapp-service
minikube service myapp-service --url
```

The Service uses NodePort `30002` and forwards traffic to port `80` on the selected pod. I checked that the endpoint matched the pod’s IP, then opened the URL printed by Minikube. On macOS with the Docker driver, keep that Terminal tab open while you test the page.

## What I learned

After I updated the homepage, the Minikube URL still showed the old white page. I checked the pod selected by the Service and found it was still using the original image. I updated the deployment to use the `:polished` image, waited for the rollout, and labeled one of the new pods. When I reopened the Minikube URL, the sunset and all three deployment cards appeared. That helped me see how the image tag and the Service’s pod selector each affect what loads in the browser.
