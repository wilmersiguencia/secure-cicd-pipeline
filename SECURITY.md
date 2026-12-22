# Security Policy

## Security Measures

- Non-root container execution.
- HTTP security response headers.
- JSON error responses.
- Automated application tests.
- Restricted GitHub Actions permissions.
- Environment and secret file exclusions through .gitignore.

## Supported Versions

| Version | Supported |
|---------|-----------|
| 1.0.x | Yes |

## Reporting a Vulnerability

Please report vulnerabilities privately through GitHub Security Advisories, if enabled for this repository.

Include a description, reproduction steps, potential impact, and suggested remediation.

## Security Limitations

This is a demonstration API. It does not currently implement:

- User authentication or authorization.
- Database persistence.
- Production TLS termination.
- Rate limiting.

Additional security controls will be introduced as the project evolves.

## Vulnerability Scan Findings

### CVE-2025-47273 — Setuptools

Trivy identified a HIGH severity vulnerability affecting Setuptools 70.3.0, with version 78.1.1 reported as the fixed version.

Investigation findings:

- The component was identified in `pip/_vendor/bom.cdx.json`, an SBOM bundled with pip.
- `pip show setuptools` did not identify Setuptools as an independently installed package.
- The component's actual presence and exploitability in the application runtime have not been established.
- The finding remains visible in Trivy reports and has not been suppressed or excluded.

**Risk treatment:** The finding is documented as unresolved pending further investigation of the base image and its bundled SBOM. It must not be considered remediated solely because the package is not independently installed.

Future image updates and vulnerability scans should reassess this finding.
