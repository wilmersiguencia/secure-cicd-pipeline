# Secure CI/CD Pipeline

A practical DevSecOps project demonstrating how to integrate automated security controls into a software delivery workflow using GitHub Actions, Docker, and open-source security tools.

The project implements a Flask REST API and an automated CI pipeline that combines application testing, secret detection, static application security testing (SAST), and container vulnerability scanning.

## Project Overview

The objective is to demonstrate a security-focused CI workflow that helps identify potential issues before application changes are integrated.

### CI/CD Security Workflow

1. Code is pushed to the `main` branch or submitted through a pull request.
2. GitHub Actions triggers the pipeline.
3. Automated tests validate application behavior.
4. Gitleaks scans the repository for exposed secrets.
5. Semgrep performs static application security analysis.
6. Trivy scans the Docker image for vulnerabilities.

## Technology Stack

| Technology     | Purpose                             |
| -------------- | ----------------------------------- |
| Python 3.14    | Application runtime                 |
| Flask          | REST API                            |
| Pytest         | Automated testing                   |
| Docker         | Containerization                    |
| GitHub Actions | CI automation                       |
| Gitleaks       | Secret detection                    |
| Semgrep        | Static application security testing |
| Trivy          | Container vulnerability scanning    |
| Gunicorn       | WSGI HTTP server                    |

## Security Controls

- Non-root container execution.
- HTTP security response headers.
- Structured JSON error responses.
- Automated application tests.
- Repository secret scanning.
- Static application security analysis.
- Container vulnerability scanning.
- Restricted GitHub Actions permissions.
- Exclusion of environment and sensitive files through `.gitignore` and `.dockerignore`.

## Application Endpoints

| Method | Endpoint    | Description             |
| ------ | ----------- | ----------------------- |
| GET    | `/`         | Application information |
| GET    | `/health`   | Health check            |
| GET    | `/api/info` | API metadata            |

## Run Locally

### Prerequisites

- Python 3.14
- Docker
- Git

### Run with Python

Clone the repository:

```bash
git clone https://github.com/wilmersiguencia/secure-cicd-pipeline.git
cd secure-cicd-pipeline
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements-dev.txt
```

Start the application:

```bash
python run.py
```

The API will be available at:

`http://127.0.0.1:5000`

### Run with Docker

Build the image:

```bash
docker build -t secure-cicd-api:1.0 .
```

Run the container:

```bash
docker run --rm -p 5001:5000 secure-cicd-api:1.0
```

Check the health endpoint:

```bash
curl http://localhost:5001/health
```

## Run Tests

Execute the automated test suite:

```bash
pytest
```

The test suite covers application endpoints, JSON error handling, and HTTP security headers.

## Security Documentation

See [SECURITY.md](SECURITY.md) for implemented security measures, reporting guidance, known limitations, and documented vulnerability findings.

See [ARCHITECTURE.md](ARCHITECTURE.md) for the project architecture and workflow details.

## Known Security Findings

The current Trivy scan reports a HIGH severity finding:

- **CVE:** CVE-2025-47273
- **Component:** Setuptools 70.3.0
- **Reported fixed version:** 78.1.1

The component was identified in the SBOM bundled with pip. Its presence as an independently installed application dependency and its runtime exploitability have not been established. The finding remains visible and documented pending further investigation.

A successful CI job indicates that the scanner completed according to its configured exit policy; it does not mean that the image is vulnerability-free.

## Project Status

This is a demonstration project focused on practical DevSecOps implementation and security automation.

It is not presented as a fully production-hardened deployment. Current limitations include:

- No user authentication or authorization.
- No database persistence.
- No production TLS termination.
- No rate limiting.

## License

See the [LICENSE](LICENSE) file.
