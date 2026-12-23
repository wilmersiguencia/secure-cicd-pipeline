# System Architecture

## Overview

Secure Demo API is a lightweight Flask REST API designed to demonstrate application security, container hardening, and automated DevSecOps controls.

The project integrates automated testing and security scanning into a GitHub Actions CI pipeline.

## Application Architecture

```mermaid
flowchart TD
    A[Client] --> B[Gunicorn]
    B --> C[Flask Application]
    C --> D[Routes Blueprint]
    C --> E[Security Headers]
    C --> F[JSON Error Handlers]
    D --> G[JSON Responses]
```

## Technology Stack

- Python 3.14
- Flask 3.1
- Gunicorn 23
- Pytest
- Docker
- GitHub Actions
- Gitleaks
- Semgrep
- Trivy

## Application Structure

- `app/__init__.py`: Application factory, security headers and error handlers.
- `app/routes.py`: API endpoints.
- `run.py`: Application entry point.
- `tests/`: Automated application tests.
- `requirements.txt`: Runtime dependencies.
- `requirements-dev.txt`: Development dependencies.
- `Dockerfile`: Container image configuration.
- `.github/workflows/ci.yml`: Continuous integration and security scanning workflow.

## API Endpoints

| Method | Endpoint    | Description             |
| ------ | ----------- | ----------------------- |
| GET    | `/`         | Application information |
| GET    | `/health`   | Health status           |
| GET    | `/api/info` | API metadata            |

Unknown routes return structured JSON error responses.

## Container Architecture

- Base image: `python:3.14-alpine`.
- Base operating system: Alpine Linux 3.25.1 (detected during scanning).
- System packages: Updated during image build using `apk upgrade --no-cache`.
- Application server: Gunicorn.
- Container user: UID 10001 (non-root).
- Internal port: 5000.
- Health check: `/health`.
- Runtime configuration: Python bytecode generation disabled and unbuffered output enabled.

## Continuous Integration and Security

GitHub Actions executes the following security-focused jobs:

1. **Automated Tests (Pytest):** Validates application endpoints, JSON error handling, and HTTP security headers.
2. **Secret Detection (Gitleaks):** Scans the repository for accidentally exposed secrets.
3. **Static Application Security Testing (Semgrep):** Analyzes application source code for potential security issues.
4. **Container Vulnerability Scanning (Trivy):** Scans the built Docker image for operating system and language-specific vulnerabilities.

The workflow runs on pushes to the main branch and pull requests, as configured in `.github/workflows/ci.yml`.

## Container Security

The container incorporates the following controls:

- Non-root execution using UID 10001.
- Updated Alpine system packages at build time.
- Container health check.
- Reduced base image footprint compared with the previous Debian slim image.
- Security response headers implemented by the Flask application.

## Scan Results and Limitations

The GitHub Actions run associated with commit `d540e08` completed all four jobs successfully.

The Trivy report identified:

- Zero Alpine operating system vulnerabilities.
- One HIGH severity Python finding: CVE-2025-47273, associated with Setuptools 70.3.0.

The Setuptools finding remains unresolved pending investigation. It was identified through SBOM metadata bundled with pip; its presence as an independently installed package and runtime exploitability have not been established.

The Trivy job currently uses an exit code policy that allows the workflow to complete even when vulnerabilities are reported. A successful job therefore confirms scan completion, not the absence of vulnerabilities.

## Scope and Limitations

This is a demonstration project focused on practical application security and DevSecOps automation. It is not presented as a fully production-hardened deployment.

Current limitations include:

- No user authentication or authorization.
- No database persistence.
- No production TLS termination.
- No rate limiting.
- No automated vulnerability remediation.
