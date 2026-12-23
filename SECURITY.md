# Security Policy

## Security Measures

The project implements multiple application and container security controls:

- Non-root container execution using UID 10001.
- Alpine-based container image using `python:3.14-alpine`.
- System package updates during image build with `apk upgrade --no-cache`.
- HTTP security response headers.
- Structured JSON error responses.
- Container health check using `/health`.
- Automated application tests with Pytest.
- Repository secret detection with Gitleaks.
- Static application security testing with Semgrep.
- Container vulnerability scanning with Trivy.
- Restricted GitHub Actions permissions.
- Environment and sensitive file exclusions through `.gitignore` and `.dockerignore`.

## Supported Versions

| Version | Supported |
| ------- | --------- |
| 1.0.x   | Yes       |

## Reporting a Vulnerability

Please report vulnerabilities privately through GitHub Security Advisories, if enabled for this repository.

Include a description, reproduction steps, potential impact, and suggested remediation.

## Security Limitations

This is a demonstration API. It does not currently implement:

- User authentication or authorization.
- Database persistence.
- Production TLS termination.
- Rate limiting.
- Automated vulnerability remediation.

Additional security controls may be introduced as the project evolves.

## Vulnerability Scanning

GitHub Actions integrates the following security tools:

- **Gitleaks:** Repository secret scanning.
- **Semgrep:** Static application security testing.
- **Trivy:** Container vulnerability scanning.

The Trivy job currently uses an exit code policy that allows the workflow to complete even when vulnerabilities are detected. A successful CI job therefore confirms scan completion, not that the image is vulnerability-free.

## Vulnerability Scan Findings

### CVE-2025-47273 — Setuptools

Trivy identified a HIGH severity vulnerability affecting Setuptools 70.3.0, with version 78.1.1 reported as the fixed version.

Investigation findings:

- The component was identified in `pip/_vendor/bom.cdx.json`, an SBOM bundled with pip.
- `pip show setuptools` did not identify Setuptools as an independently installed package.
- The component's actual presence and exploitability have not been established.
- The finding remains visible in Trivy reports and has not been suppressed or excluded.

**Risk treatment:** This finding remains unresolved pending further investigation. It must not be considered remediated solely because the package is not independently installed.

### Container Operating System Findings

Following migration from the previous Debian slim base image to Alpine:

- The previous scan reported 53 HIGH operating system vulnerability findings.
- The Alpine image scan reported zero operating system vulnerabilities.
- The current scan still reports the Python Setuptools finding described above.

This comparison represents scanner-reported findings, not a direct measurement of risk reduction.

Future image updates and vulnerability scans should reassess all findings.

## Security Scope

This project demonstrates application security and DevSecOps automation. It is not presented as a fully production-hardened deployment.
