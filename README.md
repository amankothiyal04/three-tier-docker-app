Three-Tier Application with Docker Compose

A simple, production-style architecture using Nginx, a Python backend, and PostgreSQL.
Overview:

This project demonstrates a classic three-tier architecture deployed using Docker Compose:

Nginx – Reverse proxy & entry point

Backend API (Flask) – Application logic

PostgreSQL – Database layer

It’s a great foundation for learning DevOps, containerization, networking, and full-stack service composition.

Architecture
          ┌────────────┐
          │   Client    │
          └──────┬─────┘
                 │ HTTP (Port 80)
          ┌──────▼──────┐
          │    Nginx     │
          └──────┬──────┘
                 │ reverse proxy
          ┌──────▼──────┐
          │   Backend    │  Flask API
          └──────┬──────┘
                 │ DB connection
          ┌──────▼──────┐
          │  Postgres    │
          └──────────────┘


All services run in a shared Docker network so they can communicate internally using service names (backend, db, nginx).

Features

Fully containerized 3-tier setup

Internal service discovery via Docker networks

Persistent PostgreSQL storage using volumes

Clean reverse-proxy routing via Nginx

Simple API endpoints for health & DB connectivity

Easy to run anywhere (EC2, local machine, VM)

 Project Structure
three-tier-app/
├── backend/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── nginx.conf
└── docker-compose.yml

 Technologies Used

Docker & Docker Compose

Python (Flask)

PostgreSQL

Nginx

EC2 (optional deployment environment)

 How to Run
1. Clone the repository
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

2. Start the stack
docker compose up -d

3. Access the app

Backend via Nginx:

http://localhost/


Test DB connection:

http://localhost/db

 API Endpoints
Endpoint	Description
/	Returns “Backend is running!”
/db	Tests DB connection and returns status
 Docker Compose Summary
Services

db – PostgreSQL database with a persistent volume

backend – Flask app that connects to the DB

nginx – Reverse proxy pointing to the backend

Volumes

db_data – Persists database data across restarts

Network

app_net – Internal communication between all containers
