# Containerized Full Stack Task Manager

A multi-container Task Management application built using Docker and deployed on AWS EC2.

## Project Architecture

User Browser -> React Frontend Container  -> Flask Backend API Container  -> PostgreSQL Database Container

## Tech Stack

- Frontend: React + Vite
- Backend: Python Flask
- Database: PostgreSQL
- Containerization: Docker
- Container Orchestration: Docker Compose
- Cloud Platform: AWS EC2
- Version Control: Git + GitHub


## Features

- Add Tasks
- View Tasks
- Delete Tasks
- Persistent data using Docker Volumes
- Multi-container architecture
- Container-to-container communication
- Docker networking
- Multi-stage frontend build


## Docker Concepts Implemented

- Dockerfile
- Multi-stage builds
- Docker Compose
- Docker networking
- Docker volumes
- Environment configuration
- Image optimization
- Persistent storage


## Project Structure

```text
task-manager/

├── frontend/
│ ├── src/
│ ├── Dockerfile
│ └── package.json
│
├── backend/
│ ├── app.py
│ ├── requirements.txt
│ └── Dockerfile
│
├── docker-compose.yml
├── .gitignore
└── README.md
```

## How to Run

Clone repository:

```bash
git clone <repository-url>
```

Move into project:

```bash
cd task-manager
```

Build and start containers:

```bash
docker-compose up -d --build
```

Verify containers:

```bash
docker ps
```

Access application:

Frontend:

```text
http://EC2-Public-IP:3000
```

Backend:

```text
http://EC2-Public-IP:5000/tasks
```

## Challenges Solved

- Docker storage space issue in EC2
- Node version compatibility issue
- Container communication troubleshooting
- PostgreSQL persistence
- CORS issue between frontend and backend

## Resume Description

Built and deployed a containerized full-stack Task Manager application using React, Flask, PostgreSQL and Docker on AWS EC2. Implemented Docker Compose for multi-container orchestration, custom networking for service communication and persistent volumes for database storage.

