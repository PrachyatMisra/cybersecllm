# Security Policy

## Responsible Disclosure

Security is fundamental to **CyberSec LLM**. If you discover a vulnerability or security flaw in this project, please do not open a public GitHub issue.

Instead, report it directly by contacting the project maintainer via:
- Email: **prachyatmisra@gmail.com** (or via GitHub security advisories)

Please include:
- A description of the vulnerability and attack vector.
- Steps to reproduce or proof-of-concept payload.
- Suggested mitigations if known.

We aim to acknowledge reports within 48 hours and provide remediation updates.

## Operational & Safety Boundaries

- **Local LLM Isolation**: CyberSec LLM defaults to local Ollama inference (`http://localhost:11434`) to prevent sensitive threat intelligence telemetry from leaking to third-party APIs.
- **Credential Hygiene**: Never hardcode API tokens or database passwords in source files. Always use environment variables or Streamlit secrets.
- **Input Validation**: Graph queries and ingestion inputs should be sanitized to avoid Cypher injection or untrusted execution of external scripts.
