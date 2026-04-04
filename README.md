# TaskMaster — CI/CD Pipeline

A simple DevOps project where pushing code to GitHub 
automatically builds and deploys a web app using Jenkins 
and Docker on AWS EC2.

---

## What it does

When I push code to GitHub:
1. GitHub notifies Jenkins via webhook
2. Jenkins pulls the latest code
3. Old Docker containers are removed
4. New containers are built and started
5. A health check confirms the app is running

No manual steps needed.

---

## Tech used

- **AWS EC2** — cloud server
- **Jenkins** — runs the pipeline
- **Docker** — containers for each service
- **GitHub Webhooks** — triggers Jenkins on push
- **Nginx** — serves the frontend
- **Flask** — backend API
- **MySQL** — database

---

## Project Structure

```
TaskMaster-DevOps/
├── backend/
│   ├── app.py
│   └── Dockerfile
├── frontend/
│   ├── index.html
│   └── Dockerfile
├── docker-compose.yml
└── Jenkinsfile
```

---

## Pipeline stages

1. **Checkout** — pulls code from GitHub
2. **Cleanup** — stops old containers
3. **Build and deploy** — starts fresh containers
4. **Health check** — confirms app is live

---

## How to run locally

> Requires Docker and Docker Compose installed on your machine.
```bash
git clone https://github.com/Danial-Umer710/TaskMaster-DevOps.git
cd TaskMaster-DevOps
docker compose up -d --build
```

Open `http://localhost` in your browser.

> Note: This project is designed to run on AWS EC2 with 
> Jenkins handling deployments. Running locally will bring 
> up the app but without the CI/CD pipeline.

---

## The CI/CD Pipeline


![Pipeline](Pipeline.svg)

## What I learned

- Building a CI/CD pipeline with Jenkins
- Containerizing apps with Docker
- Deploying on AWS EC2
- Automating deployments with GitHub Webhooks
- Debugging container networking issues

---



**Danial Umer**
[GitHub](https://github.com/Danial-Umer710) · [LinkedIn](https://www.linkedin.com/in/danial-umer-9396832a5/))
