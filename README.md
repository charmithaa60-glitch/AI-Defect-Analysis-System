# AI Defect Analysis System

A RAG-powered multi-agent system for analyzing software defect reports, identifying similar historical issues, examining error logs, investigating potential root causes, and suggesting remediation steps.

## Table of Contents

- [About the Project](#about-the-project)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [RAG Knowledge Base Setup](#rag-knowledge-base-setup)
- [Running the Application](#running-the-application)
- [Testing](#testing)
- [Limitations](#limitations)
- [License](#license)

## About the Project

The AI Defect Analysis System uses Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and a sequential multi-agent architecture to assist with software defect investigation.

The system processes submitted defect information and coordinates five specialized agents. Each agent handles a specific stage of the investigation, from initial triage to remediation suggestions.

Historical defect retrieval is handled by the Duplicate Detection Agent using a ChromaDB vector database and sentence-transformer embeddings.

The application uses Google Gemini for LLM-based analysis and Streamlit for its user interface.

## Features

- **Automated Defect Triage:** Analyzes submitted bug reports and classifies defect information, including severity and priority.
- **Duplicate Detection:** Retrieves semantically similar historical defect records using vector search.
- **Error Log Analysis:** Examines error logs, exceptions, and stack traces to identify relevant technical evidence.
- **Root Cause Investigation:** Uses information from previous analysis stages to investigate potential causes.
- **Remediation Suggestions:** Generates suggested corrective actions and testing considerations.
- **RAG-Based Knowledge Retrieval:** Uses historical defect information to provide relevant context during duplicate detection.
- **Sequential Agent Orchestration:** Coordinates five specialized agents through a centralized orchestrator.
- **Execution Monitoring:** Records agent execution times and includes Gemini API timing and retry logging.

## System Architecture

The system follows a sequential five-agent workflow.

```text
              Defect Report Submission
                         |
                         v
                +------------------+
                |   Triage Agent   |
                +------------------+
                         |
                         v
              +----------------------+
              | Duplicate Detection  |
              |       Agent          |
              |                      |
              |  ChromaDB Retrieval  |
              +----------------------+
                         |
                         v
                +------------------+
                |  Log Analysis    |
                |      Agent       |
                +------------------+
                         |
                         v
                +------------------+
                |   Root Cause     |
                |      Agent       |
                +------------------+
                         |
                         v
                +------------------+
                |  Remediation     |
                |      Agent       |
                +------------------+
                         |
                         v
                 Analysis Results
```

### Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Triage Agent | Analyzes the defect report and performs initial classification. |
| Duplicate Detection Agent | Retrieves and evaluates similar historical defects using RAG. |
| Log Analysis Agent | Examines error logs, exceptions, and stack traces. |
| Root Cause Agent | Investigates potential root causes using available analysis results. |
| Remediation Agent | Suggests corrective actions and testing considerations. |

The `agent_orchestrator.py` module coordinates the execution of these agents in sequence.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM | Google Gemini (`gemini-3.5-flash-lite`) |
| Agent Architecture | Sequential Multi-Agent Workflow |
| Retrieval Framework | Retrieval-Augmented Generation (RAG) |
| Vector Database | ChromaDB |
| Embedding Model | Sentence Transformers (`all-MiniLM-L6-v2`) |
| Web Application | Streamlit |
| Data Processing | Pandas, NumPy |
| Configuration | python-dotenv |

## Project Structure

```text
AI-Defect-Analysis-System/
│
├── agents/
│   ├── agent_orchestrator.py
│   ├── triage_agent.py
│   ├── duplicate_detection_agent.py
│   ├── log_analysis_agent.py
│   ├── root_cause_agent.py
│   └── remediation_agent.py
│
├── app/
│   ├── main.py
│   └── streamlit_app.py
│
├── data/
│   ├── historical/
│   │   └── sample_historical_bugs.csv
│   ├── submissions/
│   └── vector_db/
│
├── docs/
│   ├── dataset_sources.md
│   └── System Architecture.png
│
├── knowledge_base/
│   ├── rag/
│   │   ├── context_builder.py
│   │   └── retriever.py
│   ├── clean_dataset.py
│   ├── combine_datasets.py
│   ├── create_balanced_dataset.py
│   ├── create_balanced_chunks.py
│   ├── generate_balanced_embeddings.py
│   └── build_balanced_vector_database.py
│
├── llm/
│   ├── defect_analyzer.py
│   ├── gemini_utils.py
│   └── test_gemini.py
│
├── tests/
│   ├── test_agent_orchestrator.py
│   ├── test_triage_agent.py
│   ├── test_duplicate_detection.py
│   ├── test_log_analysis_stacktrace.py
│   ├── test_log_analysis_no_logs.py
│   ├── test_root_cause_agent.py
│   ├── test_remediation_agent.py
│   └── test_rag_retrieval.py
│
├── build_sample_rag.py
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

- Python installed on your system.
- A Google Gemini API key.
- Git.

### 1. Clone the Repository

```bash
git clone https://github.com/charmithaa60-glitch/AI-Defect-Analysis-System.git

cd AI-Defect-Analysis-System
```

### 2. Create a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Google Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your actual API key. Do not commit the `.env` file to GitHub.

## RAG Knowledge Base Setup

The project uses ChromaDB to store historical defect embeddings.

The retrieval pipeline uses:

- **Embedding Model:** `all-MiniLM-L6-v2`
- **Embedding Dimensions:** 384
- **Vector Database:** ChromaDB
- **Collection:** `historical_defects_balanced`

The repository includes a small sample historical defect dataset at:

```text
data/historical/sample_historical_bugs.csv
```

The larger historical datasets, generated embeddings, and complete persistent vector database are not included in the repository.

To build the balanced vector database, the required processed embedding file must first be prepared:

```text
data/processed/embeddings/balanced_bug_embeddings.jsonl
```

Then run the database builder from the project root.

**Windows PowerShell:**

```powershell
$env:PYTHONPATH="."
python knowledge_base/build_balanced_vector_database.py
```

Refer to `docs/dataset_sources.md` for information about the historical dataset sources.

## Running the Application

From the project root directory, run:

```bash
python -m streamlit run app/streamlit_app.py
```

Streamlit will provide a local URL, typically:

```text
http://localhost:8501
```

Open the URL in your browser to access the application.

## Testing

The project contains individual test scripts for the agents and RAG retrieval.

Run tests from the project root directory.

**Windows PowerShell:**

```powershell
$env:PYTHONPATH="."
```

Run the individual tests:

```bash
python tests/test_agent_orchestrator.py
python tests/test_triage_agent.py
python tests/test_duplicate_detection.py
python tests/test_log_analysis_stacktrace.py
python tests/test_log_analysis_no_logs.py
python tests/test_root_cause_agent.py
python tests/test_remediation_agent.py
python tests/test_rag_retrieval.py
```

## Limitations

- The repository contains a sample historical defect dataset rather than the complete historical dataset.
- The full RAG knowledge base requires separate dataset preparation, embedding generation, and vector database setup.
- Analysis results and remediation suggestions depend on the submitted defect information, retrieved historical context, and LLM responses.
- Gemini API access and usage are subject to Google's API availability, rate limits, and quota restrictions.

## License

This project is distributed under the license specified in the [LICENSE](LICENSE) file.