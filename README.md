## 🔁 Architecture
    ┌──────────────┐
    │  PostgreSQL  │
    └───────▲──────┘
            │
    ┌───────┴──────┐
    │     API      │
    │   (Flask)    │
    └───────▲──────┘
            │
    ┌───────┴──────┐
    │    Tests     │
    │   (PyTest)   │
    └──────────────┘
# Docker-based Integration Testing Environment 🚀
[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-blue)](https://www.docker.com/)
[![PyTest](https://img.shields.io/badge/PyTest-Testing-green)](https://docs.pytest.org/)
# Docker-Based Integration Testing Environment

This project demonstrates a containerized integration testing setup using Docker and Docker Compose.

## Architecture

- API Service (Flask)
- PostgreSQL Database
- Automated Tests (PyTest)

All services run inside isolated Docker containers connected via Docker network.

## Features

- Multi-container environment
- Service health checks
- Dependency conditions to prevent flaky tests
- API readiness validation
- Integration testing against real database
- CI-ready execution

## Tech Stack

- Python
- Flask
- PyTest
- PostgreSQL
- Docker
- Docker Compose

## How to Run

docker compose up --build

The system will:
1. Start PostgreSQL
2. Wait until DB is healthy
3. Start API service
4. Wait until API is healthy
5. Execute integration tests
