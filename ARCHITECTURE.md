# System Architecture

## Overview

Secure Demo API is a lightweight REST API built with Flask. It demonstrates application security and DevSecOps practices within a containerized environment.

## Architecture

```mermaid
flowchart TD
    A[Client] --> B[Gunicorn]
    B --> C[Flask Application]
    C --> D[Routes Blueprint]
    C --> E[Security Headers]
    C --> F[Error Handlers]
    D --> G[JSON Responses]
```

## Technology Stack

- Python 3.14
- Flask 3.1
- Gunicorn 23
- Pytest 9
- Docker

## Application Structure

- `app/__init__.py`: Application factory, security headers and error handlers.
- `app/routes.py`: API endpoints.
- `run.py`: Application entry point.
- `tests/`: Automated application tests.
- `Dockerfile`: Container image configuration.
- `.github/workflows/ci.yml`: Continuous integration workflow.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Application information |
| GET | `/health` | Health status |
| GET | `/api/info` | API metadata |

## Container Architecture

- Base image: Python 3.14 slim.
- Application server: Gunicorn.
- Container user: UID 10001 (non-root).
- Internal port: 5000.
- Health check: `/health`.

## Continuous Integration

GitHub Actions currently automates:

1. Repository checkout.
2. Python environment setup.
3. Development dependency installation.
4. Automated test execution.

Security scanning stages will be integrated incrementally.