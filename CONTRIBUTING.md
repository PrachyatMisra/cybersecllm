# Contributing to CyberSec LLM

Thank you for your interest in contributing to **CyberSec LLM**! We welcome contributions that improve graph performance, add ingestion parsers, enhance local LLM prompting, or refine 3D visualizations.

## Code of Conduct

Please maintain a professional, respectful, and collaborative environment. All contributions must adhere to responsible security practices.

## Development Workflow

1. **Fork & Clone**: Fork the repository on GitHub and clone your fork locally.
2. **Branching**: Create a focused branch for your work:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Environment Setup**:
   - Python 3.9+ virtual environment recommended (`python3 -m venv .venv && source .venv/bin/activate`).
   - Install requirements: `pip install -r requirements.txt`.
   - Ensure a local Neo4j 5.x database is running or use `docker-compose up -d neo4j`.
   - Copy `.env.example` to `.env` and verify connectivity.
4. **Code Quality**:
   - Ensure clean formatting and type consistency.
   - Do not commit real credentials, tokens, or live production endpoints.
   - Validate that the Streamlit dashboard launches without errors (`streamlit run main_app.py`).
5. **Submitting Changes**:
   - Commit with clear, descriptive commit messages.
   - Open a Pull Request against the `main` branch with an explanation of your changes and test verification.
