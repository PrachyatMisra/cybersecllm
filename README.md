# CyberSec LLM

> Autonomous Cybersecurity Knowledge Graph & Threat Intelligence Platform powered by Neo4j and Local Large Language Models.

---

## 🛡️ Overview

**CyberSec LLM** is an open-source cybersecurity intelligence system designed for security analysts, incident responders, and threat hunters. It autonomously ingests, structures, correlates, and queries heterogeneous threat intelligence feeds—including MITRE ATT&CK STIX 2.1 taxonomies, CISA/vendor PDF advisories, and cybersecurity video briefings—into a high-performance Neo4j property graph.

The platform provides natural-language querying via **Hybrid Graph+Vector RAG** (Retrieval-Augmented Generation) running on top of local LLMs (via Ollama) to guarantee **zero external data leakage** and predictable infrastructure costs.

---

## 🌟 Key Capabilities

- **Multi-Source Threat Ingestion Pipeline**:
  - **MITRE ATT&CK STIX 2.1**: Automated parsing and mapping of Enterprise, Mobile, and ICS matrices into Tactics, Techniques, Sub-techniques, Threat Groups, and Software nodes.
  - **PDF Threat Report Extraction**: Ingests vendor reports (Mandiant, CISA, Recorded Future) and extracts CVEs, adversary aliases, and TTPs using local LLM entity extractors.
  - **Video Briefing Transcripts**: Fetches and transcribes conference talks and threat intelligence briefings via YouTube transcripts.
- **Hybrid Omni-RAG Engine**:
  - Blends semantic vector embeddings with direct Cypher graph topology traversals.
  - Generates context-grounded threat assessments with source attribution.
- **Shortest Attack Path Emulation**:
  - Graph-native pathfinding algorithms to identify minimum-hop exploit chains between threat entry points (e.g., Spearphishing) and high-value target assets (e.g., Domain Controller, Data Exfiltration).
- **Hardware-Accelerated 3D Visualizer**:
  - Interactive Force-Directed 3D Graph (Three.js/WebGL) with bloom lighting, real-time node filtering, entity inspection, and simulated LLM reasoning traces.

---

## 🏗️ Architecture

```mermaid
flowchart TD
    subgraph Ingestion ["Data Ingestion Layer"]
        A1[MITRE STIX 2.1] --> B[Ingestion Engine]
        A2[PDF Advisories] --> B
        A3[Video Transcripts] --> B
    end

    subgraph Core ["Extraction & Processing"]
        B --> C[LLM Entity Extractor]
        C --> D[Graph Builder]
    end

    subgraph Storage ["Storage & Knowledge Graph"]
        D --> E[(Neo4j 5.x Database)]
    end

    subgraph Intelligence ["Analytics & Query Engine"]
        E <--> F[Hybrid Retriever]
        E <--> G[Attack Path Analyzer]
        F <--> H[Local Ollama / Llama3]
    end

    subgraph Presentation ["User Interfaces"]
        F --> I[Streamlit Command Center]
        G --> I
        E --> J[WebGL 3D Visualizer]
    end
```

---

## 📋 Prerequisites

- **Python**: 3.9 or higher
- **Docker & Docker Compose**: Recommended for containerized Neo4j & Ollama deployment
- **Neo4j Community Server**: 5.15+ (with APOC plugin enabled)
- **Ollama**: Local instance with `llama3` model pulled (`ollama pull llama3`)
- **System Memory**: Minimum 8 GB RAM (16 GB recommended for local LLM inference)

---

## 🚀 Quick Start

### 1. Clone & Configure

```bash
git clone https://github.com/PrachyatMisra/cybersecllm.git
cd cybersecllm

# Create environment configuration
cp .env.example .env
```

Review `.env` and set your Neo4j credentials and Ollama endpoint:

```ini
NEO4J_URI=bolt://localhost:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your_secure_password
OLLAMA_ENDPOINT=http://localhost:11434
DEFAULT_LLM_MODEL=llama3
```

### 2. Launch with Docker Compose (Recommended)

```bash
docker-compose up -d
```

This starts Neo4j (ports 7474/7687), Ollama (port 11434), and the Streamlit dashboard (port 8501).

### 3. Manual Local Installation

If running services directly on your host:

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt

# Start Streamlit application
streamlit run main_app.py
```

Access the web interface at `http://localhost:8501`.

---

## 📊 Standalone 3D Graph Visualizer

The hardware-accelerated 3D threat visualizer can be launched standalone directly in any WebGL-compatible browser:

1. Open `index.html` (or `advanced_gui.html`) in a modern browser.
2. The visualizer loads pre-packaged curated MITRE graph data (`graph_data_3d.json`) showcasing real adversary relationships, tactics, tools, and vulnerabilities.

---

## 🔒 Security & Privacy Boundaries

- **Local Inference Isolation**: All LLM operations query your local Ollama socket by default. No intelligence feeds, proprietary data, or network queries leave your infrastructure.
- **Credential Hygiene**: Database credentials and API tokens must be supplied via `.env` or Streamlit secrets—never committed to source control.
- **Responsible Use**: This platform is designed strictly for defensive threat modeling, incident investigation, and educational knowledge graph research.

---

## 🤝 Contributing

Contributions, bug fixes, and feature additions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and our [Code of Conduct](CONTRIBUTING.md) before submitting pull requests.

For security concerns, please refer to [SECURITY.md](SECURITY.md).

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).
