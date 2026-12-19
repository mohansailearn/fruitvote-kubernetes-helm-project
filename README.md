# FruitVote – Three-Tier Flask Application on Kubernetes


> **FruitVote – Three-Tier Flask Application on Kubernetes**
>
> A three-tier Flask application — frontend, REST API backend, and PostgreSQL 16 — containerised with Docker and deployed on Kubernetes (KIND) using custom Helm charts. Routing is handled by Envoy Gateway with Gateway API, TLS termination, and HTTP-to-HTTPS redirection. Vote data is stored on a PersistentVolumeClaim and survives a database pod restart.
>
> **Quick start:** `docker compose up --build -d`, then open http://localhost:5000. For Kubernetes, see Helm Deployment below.
>
> **Tech:** Flask · PostgreSQL 16 · Docker · Docker Compose · Kubernetes (KIND) · Helm · Envoy Gateway · Gateway API · TLS · Prometheus · Grafana

A containerized three-tier voting application built using Flask, PostgreSQL, Docker, Kubernetes, and Helm.

Users can vote for Apple or Mango. Votes are stored persistently in PostgreSQL and displayed through a web interface.
## Screenshots

![FruitVote voting page](screenshots/working%20page%20of%20friut%20app.png)

![Kubernetes pods](screenshots/kubectl%20pods.png)
![Kubernetes nodes](screenshots/kubectl%20nodes.png)
![Docker containers running](screenshots/docker%20ps.png)
![Database](screenshots/database%20picture.png)

## Project Overview

FruitVote demonstrates an end-to-end DevOps deployment workflow, starting with local Docker Compose development and progressing to Kubernetes orchestration, Helm-based deployments, and HTTPS access through Envoy Gateway.

### Key Features

- Flask frontend and REST API backend.
- PostgreSQL database for persistent vote storage.
- Docker images and Docker Compose orchestration.
- Kubernetes Deployments, StatefulSet, Services, ConfigMaps, Secrets, and PVCs.
- Gateway API routing using Envoy Gateway.
- HTTPS with TLS termination and HTTP-to-HTTPS redirection.
- Custom Helm charts for the application and PostgreSQL.
- Persistent database storage verified through a PostgreSQL Pod restart.

## Technology Stack

| Area | Technologies |
|---|---|
| Frontend | Python, Flask, HTML, CSS, JavaScript |
| Backend | Python, Flask, REST API |
| Database | PostgreSQL 16 |
| Containers | Docker, Docker Compose |
| Orchestration | Kubernetes, KIND |
| Package Management | Helm |
| Networking | Kubernetes Services, Gateway API, Envoy Gateway |
| Security | Kubernetes Secrets, TLS, HTTPS |
| Operating System | Ubuntu Linux |

## Project Architecture

Browser requests reach Envoy Gateway. The gateway routes frontend traffic to the Flask frontend and API traffic to the Flask backend. The backend communicates with PostgreSQL, which stores the votes on persistent storage.

### Architecture Diagram

```mermaid
flowchart TD
    A["User Browser"] -->|"HTTPS"| B["Envoy Gateway"]
    B -->|"Web requests /"| C["Frontend Service"]
    C --> D["Flask Frontend"]
    B -->|"API: /vote, /results, /health"| E["Backend Service"]
    E --> F["Flask REST API"]
    F -->|"SQL queries"| G["PostgreSQL Headless Service"]
    G --> H["PostgreSQL StatefulSet"]
    H --> I[("Persistent Volume Claim")]

    J["Kubernetes Secret"] -.-> H
    K["ConfigMap"] -.-> F

```
### Application Request Flow

1. The user opens the FruitVote application in a browser.
2. Envoy Gateway receives the HTTPS request and terminates TLS.
3. Requests to `/` are routed to the frontend.
4. Requests to `/vote`, `/results`, and `/health` are routed to the backend API.
5. The backend validates votes and communicates with PostgreSQL.
6. PostgreSQL stores votes using persistent storage.
7. The backend returns results to the frontend, which displays them to the user.

## Project Directory Structure

```text
fruit-voting-app/
├── backend/
│   ├── app.py
│   ├── db.py
│   └── Dockerfile
├── frontend/
│   ├── app.py
│   ├── templates/
│   │   └── index.html
│   ├── static/
│   │   └── style.css
│   └── Dockerfile
├── database/
│   ├── docker-compose.yml
│   └── init.sql
├── kubernetes/
│   ├── namespace/
│   ├── frontend/
│   ├── backend/
│   ├── database/
│   └── ingress/
├── helm/
│   ├── fruitvote-app/
│   └── fruitvote-postgres/
├── docker-compose.yml
├── requirements.txt
├── .dockerignore
├── .gitignore
├── .env.example
└── README.md
```

## Prerequisites

Install the following tools before deploying the project:

- Ubuntu Linux or another compatible Linux environment.
- Python 3 and pip.
- Docker Engine.
- Docker Compose.
- kubectl.
- KIND (Kubernetes in Docker).
- Helm.
- OpenSSL (for generating a self-signed TLS certificate).

### Verify Installed Tools

Run these commands to check your environment:

- python3 --version
- docker --version
- docker compose version
- kubectl version --client
- kind version
- helm version
- openssl version


## Local Deployment Using Docker Compose

Docker Compose runs the frontend, backend, and PostgreSQL database as separate containers.

### Step 1: Clone the Repository

Clone this repository and enter the project directory.

### Step 2: Configure Environment Variables

Copy the example environment file:

- cp .env.example .env

Edit the `.env` file and replace the placeholder passwords with your own strong password. Use matching database credentials for PostgreSQL and the backend.

Never commit the `.env` file to Git.

Before starting Compose for the first time, create the external database volume:

- docker volume create database_postgres_data

### Step 3: Start the Application

Build the application images and start all services:

- docker compose up --build -d

### Step 4: Verify the Containers

Check the status of the services:

- docker compose ps

The frontend, backend, and PostgreSQL services should be running. PostgreSQL should become healthy.

### Step 5: Access the Application

Open the following address in your browser:

- http://localhost:5000

Cast votes for Apple or Mango and check the results on the page.

The backend API is available at:

- http://localhost:5001/health
- http://localhost:5001/results

### Step 6: Stop the Application

Stop and remove the Compose containers without deleting the database volume:

- docker compose down

The PostgreSQL data volume is retained.


## Kubernetes Deployment Using KIND

The application was deployed to a local Kubernetes cluster using KIND (Kubernetes in Docker).

### Step 1: Create the KIND Cluster

Create a local Kubernetes cluster:

If the `devops-lab` cluster already exists, reuse it instead of creating another cluster.


- kind create cluster --name devops-lab

Verify the cluster:

- kubectl cluster-info
- kubectl get nodes

### Step 2: Create the Application Namespace

Create the namespace:

- kubectl apply -f kubernetes/namespace/namespace.yaml

Verify:

- kubectl get namespaces

### Step 3: Prepare Application Container Images

Build the frontend and backend images:

- docker build -t fruit-voting-app-frontend:latest -f frontend/Dockerfile .
- docker build -t fruit-voting-app-backend:latest -f backend/Dockerfile .

Load both images into the KIND cluster:

- kind load docker-image fruit-voting-app-frontend:latest --name devops-lab
- kind load docker-image fruit-voting-app-backend:latest --name devops-lab

This makes the locally built images available to Kubernetes nodes.


### Step 4: Prepare PostgreSQL Storage and Configuration

PostgreSQL uses a PersistentVolumeClaim (PVC) to retain database data.

The database configuration is provided through a ConfigMap, while credentials are stored in a Kubernetes Secret.

Relevant manifests:

- kubernetes/database/postgres-pvc.yaml
- kubernetes/database/postgres-configmap.yaml
- kubernetes/database/postgres-service.yaml
- kubernetes/database/postgres-statefulset.yaml

Apply the database PVC:

- kubectl apply -f kubernetes/database/postgres-pvc.yaml

Create the Kubernetes Secret named `postgres-secret` using your own database credentials.

For a safer password entry, use a hidden terminal prompt:

```bash
read -rsp "Enter PostgreSQL password: " POSTGRES_PASSWORD
echo

kubectl create secret generic postgres-secret \
  --from-literal=POSTGRES_DB=fruitvote \
  --from-literal=POSTGRES_USER=fruituser \
  --from-literal=POSTGRES_PASSWORD="$POSTGRES_PASSWORD" \
  -n three-tier-app

unset POSTGRES_PASSWORD
```

Verify that the Secret exists:

```bash
kubectl get secret postgres-secret -n three-tier-app
```

Never commit Secret manifests or actual credential values to Git.

### Step 5: Deploy the Application Components

The application consists of:

- Frontend Deployment and ClusterIP Service.
- Backend Deployment and ClusterIP Service.
- PostgreSQL StatefulSet and headless Service.

ConfigMaps provide non-sensitive configuration. Kubernetes Secrets provide database credentials.

Kubernetes Services enable communication between the application components inside the cluster.


## Helm Deployment

FruitVote includes two custom Helm charts:

- `helm/fruitvote-postgres`: deploys PostgreSQL using a StatefulSet, headless Service, and ConfigMap.
- `helm/fruitvote-app`: deploys the Flask frontend, backend, Services, and HTTPRoutes.

### Step 1: Validate the Helm Charts

Run Helm lint on both charts:

- helm lint helm/fruitvote-postgres
- helm lint helm/fruitvote-app

Render the Kubernetes manifests before installation:

- helm template fruitvote-postgres helm/fruitvote-postgres -n three-tier-app
- helm template fruitvote helm/fruitvote-app -n three-tier-app

### Step 2: Install PostgreSQL

Create the namespace and prepare the existing PostgreSQL Secret and PVC before installation.

Install the PostgreSQL chart:

- helm upgrade --install fruitvote-postgres helm/fruitvote-postgres -n three-tier-app

The chart references the existing `postgres-secret` and `postgres-pvc`. It does not create or store database credentials.

### Step 3: Install the Application

Install the application chart:

- helm upgrade --install fruitvote helm/fruitvote-app -n three-tier-app

The chart deploys the frontend, backend, Services, and HTTPRoutes.

### Step 4: Verify Helm Releases

Check the deployed releases:

- helm list -n three-tier-app

Check the Kubernetes resources:

- kubectl get pods,services,statefulsets,pvc -n three-tier-app

Both Helm releases should show a deployed status.


## Gateway API and HTTPS Configuration
Install Envoy Gateway before applying the Gateway API resources:

```bash
kubectl apply --server-side -f https://github.com/envoyproxy/gateway/releases/download/v1.10.1/install.yaml
```

Verify the controller is running:

```bash
kubectl get pods -n envoy-gateway-system
```

The GatewayClass, Gateway, and TLS Secret must also be configured before the application HTTPRoutes can become active.
FruitVote uses Envoy Gateway with Kubernetes Gateway API for external application routing.

### Gateway Configuration

The Gateway API configuration includes:

- GatewayClass: identifies the Envoy Gateway controller.
- Gateway: defines HTTP and HTTPS listeners.
- HTTPRoute: routes frontend and backend traffic.
- HTTPRoute redirect: redirects HTTP requests to HTTPS.

Apply the GatewayClass and Gateway manifests:

```bash
kubectl apply -f kubernetes/ingress/gatewayclass.yaml
kubectl apply -f kubernetes/ingress/gateway.yaml
```

Create the TLS Secret as described in the TLS Certificate Setup section.

Verify the Gateway resources:

```bash
kubectl get gatewayclass
kubectl get gateway -n three-tier-app
kubectl get httproute -n three-tier-app
```
Apply the application and HTTP-to-HTTPS redirect routes:

```bash
kubectl apply -f kubernetes/ingress/httproute.yaml
kubectl apply -f kubernetes/ingress/http-redirect.yaml
```

The application hostname is:

- fruitvote.local

### TLS Certificate Setup

A self-signed TLS certificate was generated for the local development environment using OpenSSL.

Example certificate generation commands:

- openssl genrsa -out fruitvote.key 2048
- openssl req -x509 -new -key fruitvote.key -sha256 -days 365 -out fruitvote.crt -subj "/CN=fruitvote.local" -addext "subjectAltName=DNS:fruitvote.local"

Create the Kubernetes TLS Secret from the certificate and private key:

- kubectl create secret tls fruitvote-tls --cert=fruitvote.crt --key=fruitvote.key -n three-tier-app

Keep the private key secure. Never commit private keys or generated TLS credentials to Git.

### HTTP to HTTPS Redirection

HTTP requests are redirected to HTTPS using a Gateway API HTTPRoute.

The redirect uses:

- Scheme: HTTPS
- Port: 443
- Status code: 301

### TLS Termination

Envoy Gateway terminates the TLS connection from the browser. Traffic is forwarded to the application Services inside the Kubernetes cluster.

The local development certificate is self-signed and is not intended for production use.


## Monitoring with Prometheus and Grafana

I installed the kube-prometheus-stack in the cluster to monitor the application and the cluster itself.

- Prometheus collects metrics from the cluster and the application pods.
- Grafana is used to view those metrics and check pod health, resource usage, and application availability.
- I worked through Prometheus and Grafana startup, readiness, and resource issues during setup — checking pod status, events, and logs to find why components were not coming up, and fixing the configuration until they were running.

Add a Grafana screenshot here if you have one, e.g.:

![Grafana dashboard](docs/grafana-dashboard.png)


## Accessing FruitVote from a Windows Browser

For the local VirtualBox and KIND environment, the Gateway Service is accessed through Kubernetes port forwarding.

Start the Gateway port-forward command inside Ubuntu:

- kubectl port-forward --address 0.0.0.0 -n envoy-gateway-system service/envoy-three-tier-app-fruitvote-gateway-d5855ee8 8888:80 8443:443

Keep this terminal session running while accessing the application.

The guest IP and Gateway Service name below are from this lab environment. Verify your own values before configuring access:

- Guest IP: `hostname -I`
- Gateway Service: `kubectl get services -n envoy-gateway-system`

Configure VirtualBox NAT port forwarding:

- Host address: 127.0.0.1
- Host port: 8443
- Guest address: 10.0.2.15
- Guest port: 8443

Add the following entry to the Windows hosts file:

- 127.0.0.1 fruitvote.local

Open the application in a Windows browser:

- https://fruitvote.local:8443

Because the certificate is self-signed, the browser displays a security warning. This is expected in this local development environment.


## Application Testing and Validation

The following tests were performed to verify the deployment.

### 1. Check Kubernetes Resources

- kubectl get pods -n three-tier-app
- kubectl get services -n three-tier-app
- kubectl get statefulsets -n three-tier-app
- kubectl get pvc -n three-tier-app

Verify that application Pods are Running, PostgreSQL is Ready, and the PVC is Bound.

### 2. Test Backend Health

- curl -k --resolve fruitvote.local:8443:127.0.0.1 https://fruitvote.local:8443/health

Expected response:

- Backend status: healthy

### 3. Check Voting Results

- curl -k --resolve fruitvote.local:8443:127.0.0.1 https://fruitvote.local:8443/results

The API returns Apple and Mango vote totals in JSON format.

### 4. Submit a Vote

Example request:

- curl -k --resolve fruitvote.local:8443:127.0.0.1 -X POST https://fruitvote.local:8443/vote -H "Content-Type: application/json" -d '{"fruit":"mango"}'

A successful vote returns HTTP status 201.

### 5. Verify HTTP Redirection

- curl -I -H "Host: fruitvote.local" http://127.0.0.1:8888/

Expected HTTP status: 301 Moved Permanently.

### 6. Verify Database Persistence

The PostgreSQL Pod was deleted and automatically recreated by its StatefulSet.

After the Pod restarted, previously stored votes were still available.

This verified that database data persisted through the PVC.


## Challenges and Troubleshooting

- **Prometheus / Grafana would not start:** checked pod status and events with `kubectl describe pod` and `kubectl logs`, found readiness and resource issues, and fixed the configuration until both components came up.
- **Database persistence:** deleted the PostgreSQL pod to test the StatefulSet and PVC. The pod was recreated automatically and previously stored votes were still available.
- **HTTPS routing:** verified the Gateway, HTTPRoute, and TLS Secret were active with `kubectl get gateway` and `kubectl get httproute`, and confirmed HTTP requests returned a 301 redirect to HTTPS.
- **Secret hygiene:** database credentials are passed through Kubernetes Secrets and environment variables, never committed to Git. The `.env` file, Secret manifests, and TLS private keys are excluded from Git.


## Security Considerations and Limitations

This project was developed as a local DevOps learning and portfolio project.

Important considerations:

- Database credentials are supplied through environment variables and Kubernetes Secrets.
- The `.env` file, Kubernetes Secret manifests, and TLS private keys are excluded from Git.
- `.env.example` contains placeholders rather than real credentials.
- HTTPS uses a self-signed certificate for local testing.
- The application uses Flask's development server and should use a production WSGI server in a production environment.
- KIND is intended for local Kubernetes development and testing.
- Production deployments should use properly managed TLS certificates, stronger access controls, monitoring, resource planning, and secure secret management.

## Learning Outcomes

Through this project, I gained practical experience with:

- Linux commands and application troubleshooting.
- Docker image creation and Docker Compose.
- Three-tier application architecture.
- Kubernetes Deployments, StatefulSets, Services, ConfigMaps, Secrets, and PVCs.
- Kubernetes Gateway API and Envoy Gateway.
- HTTP routing, HTTPS, and TLS termination.
- Helm chart creation, templating, installation, and validation.
- Git version control and secret hygiene.
- Persistent database storage and application validation.

## Author

**Mandalapu Mohan Sai** — Associate Cloud / DevOps Engineer, Hyderabad, India

- LinkedIn: https://linkedin.com/in/mohan-sai-mandalapu-4768b1354
- GitHub: https://github.com/mohansailearn
- Portfolio: https://mohansailearn.github.io
- Email: mohansai9ra8@gmail.com

I am looking for an entry-level DevOps / Cloud Engineer role in India. Feedback on this project is welcome.

