# Secure CI/CD Pipeline — DevSecOps Security Automation

A practical DevSecOps project demonstrating how to integrate automated security controls into a software delivery workflow using GitHub Actions, Docker, and open-source security tools.

The project implements a Flask REST API and a security-focused CI pipeline combining automated testing, secret detection, static application security testing (SAST), and container vulnerability scanning.

## Project Overview

The objective is to demonstrate how security checks can be integrated into the software delivery lifecycle to identify potential issues before changes are integrated.

### CI/CD Security Workflow

1. Code is pushed to the `main` branch or submitted through a pull request.
2. GitHub Actions triggers the CI workflow.
3. Pytest executes automated application tests.
4. Gitleaks scans the repository for exposed secrets.
5. Semgrep performs static application security analysis.
6. Trivy scans the built Docker image for vulnerabilities.

## Technology Stack

| Technology     | Purpose                             |
| -------------- | ----------------------------------- |
| Python 3.14    | Application runtime                 |
| Flask          | REST API                            |
| Pytest         | Automated testing                   |
| Docker         | Containerization                    |
| Alpine Linux   | Container base operating system     |
| GitHub Actions | CI automation                       |
| Gitleaks       | Secret detection                    |
| Semgrep        | Static application security testing |
| Trivy          | Container vulnerability scanning    |
| Gunicorn       | WSGI HTTP server                    |

## Implemented Security Controls

- Non-root container execution using UID 10001.
- Alpine-based container image.
- System package updates during image build.
- HTTP security response headers.
- Structured JSON error responses.
- Container health checks.
- Automated application tests.
- Repository secret scanning.
- Static application security analysis.
- Container vulnerability scanning.
- Restricted GitHub Actions permissions.
- Environment and sensitive file exclusions through `.gitignore` and `.dockerignore`.

## Application Endpoints

| Method | Endpoint    | Description             |
| ------ | ----------- | ----------------------- |
| GET    | `/`         | Application information |
| GET    | `/health`   | Health check            |
| GET    | `/api/info` | API metadata            |

Unknown routes return structured JSON error responses.

## CI Pipeline Results

The GitHub Actions workflow associated with commit `d540e08` completed all four jobs successfully:

- Automated Tests (Pytest).
- Secret Detection (Gitleaks).
- Static Application Security Testing (Semgrep).
- Container Vulnerability Scanning (Trivy).

### Container Vulnerability Scan

Following migration from Debian slim to Alpine:

| Scan result                   | Previous Debian image | Alpine image |
| ----------------------------- | --------------------: | -----------: |
| OS vulnerability findings     |               53 HIGH |            0 |
| Python vulnerability findings |                1 HIGH |            1 |
| Total reported findings       |                    54 |            1 |

These figures represent scanner-reported findings and do not directly measure risk reduction.

**Outstanding finding:**

- CVE: `CVE-2025-47273`
- Component: Setuptools 70.3.0
- Severity: HIGH
- Reported fixed version: 78.1.1

The component was identified in pip's bundled SBOM metadata. Its presence as an independently installed application dependency and runtime exploitability have not been established. The finding remains documented and has not been suppressed.

The Trivy job currently uses an exit code policy that allows the workflow to complete despite reported vulnerabilities. A successful pipeline does not mean the image is vulnerability-free.

## Run Locally

### Prerequisites

- Python 3.14
- Docker
- Git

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

## Documentation

- [Architecture](ARCHITECTURE.md): Application architecture, container design, and CI workflow.
- [Security Policy](SECURITY.md): Implemented security controls, limitations, and vulnerability findings.

## Project Scope and Limitations

This is a demonstration project focused on practical application security, container hardening, and DevSecOps automation.

It is not presented as a fully production-hardened deployment.

Current limitations include:

- No user authentication or authorization.
- No database persistence.
- No production TLS termination.
- No rate limiting.
- No automated vulnerability remediation.

## License

See the [LICENSE](LICENSE) file.
