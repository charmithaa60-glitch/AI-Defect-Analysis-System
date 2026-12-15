# AI Defect Analysis System

A RAG-powered multi-agent system for intelligent software defect analysis, historical issue retrieval, error log investigation, root cause analysis, and remediation suggestions.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Building the Sample RAG Knowledge Base](#building-the-sample-rag-knowledge-base)
- [Running the Application](#running-the-application)
- [Running Tests](#running-tests)
- [Limitations](#limitations)
- [License](#license)

## Overview

The AI Defect Analysis System uses Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and a sequential multi-agent architecture to assist in software defect investigation.

The system processes defect reports through five specialized agents. Each agent performs a specific stage of the investigation, from initial defect triage to remediation suggestions.

Historical defect retrieval is performed by the Duplicate Detection Agent using ChromaDB and sentence-transformer embeddings.

The application uses Google Gemini for LLM-based analysis and Streamlit for the user interface.

## Features

- **Automated Defect Triage:** Analyzes submitted defect reports and performs initial defect classification.
- **Duplicate Detection:** Retrieves semantically similar historical defect records using vector search.
- **Error Log Analysis:** Examines error logs, exceptions, and stack traces.
- **Root Cause Investigation:** Uses available defect information and previous analysis results to investigate potential causes.
- **Remediation Suggestions:** Generates suggested corrective actions and testing considerations.
- **RAG-Based Retrieval:** Uses historical defect records to provide additional context during duplicate detection.
- **Multi-Agent Orchestration:** Coordinates five specialized agents through a centralized orchestrator.
- **Performance Monitoring:** Records agent execution times and includes Gemini API timing and retry logging.

## System Architecture

The system follows a sequential five-agent workflow coordinated by a centralized orchestrator.

```text
                 Defect Report
                      |
                      v
              +---------------+
              | Triage Agent  |
              +---------------+
                      |
                      v
          +------------------------+
          | Duplicate Detection    |
          | Agent                  |
          |                        |
          | ChromaDB Vector Search |
          +------------------------+
                      |
                      v
              +---------------+
              | Log Analysis  |
              | Agent         |
              +---------------+
                      |
                      v
              +---------------+
              | Root Cause    |
              | Agent         |
              +---------------+
                      |
                      v
              +---------------+
              | Remediation   |
              | Agent         |
              +---------------+
                      |
                      v
               Analysis Results
```

### Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Triage Agent | Performs initial defect analysis and classification. |
| Duplicate Detection Agent | Retrieves and evaluates similar historical defects using RAG. |
| Log Analysis Agent | Examines error logs, exceptions, and stack traces. |
| Root Cause Agent | Investigates potential causes using available analysis results. |
| Remediation Agent | Generates suggested corrective actions and testing considerations. |

The `agents/agent_orchestrator.py` module coordinates the execution of the five agents.

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Large Language Model | Google Gemini |
| Agent Architecture | Sequential Multi-Agent Workflow |
| Retrieval Approach | Retrieval-Augmented Generation (RAG) |
| Vector Database | ChromaDB |
| Embedding Model | Sentence Transformers |
| Embedding Model Identifier | `all-MiniLM-L6-v2` |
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
│   └── submissions/
│
├── docs/
│   ├── AI-DEFECT-ANALYSIS-SYSTEM.docx
│   ├── dataset_sources.md
│   └── System Architecture.png
│
├── knowledge_base/
│   ├── rag/
│   │   ├── context_builder.py
│   │   └── retriever.py
│   ├── balanced_semantic_search.py
│   ├── build_balanced_vector_database.py
│   ├── build_vector_database.py
│   ├── clean_dataset.py
│   ├── combine_datasets.py
│   ├── create_balanced_chunks.py
│   ├── create_balanced_dataset.py
│   ├── create_chunks.py
│   ├── generate_balanced_embeddings.py
│   ├── generate_embeddings.py
│   ├── inspect_chunks.py
│   ├── inspect_dataset.py
│   ├── inspect_eclipse.py
│   ├── inspect_mozilla.py
│   ├── inspect_real_dataset.py
│   ├── semantic_search.py
│   ├── standardize_apache.py
│   ├── standardize_eclipse.py
│   └── standardize_mozilla.py
│
├── llm/
│   ├── defect_analyzer.py
│   ├── gemini_utils.py
│   └── test_gemini.py
│
├── tests/
│   ├── test_agent_orchestrator.py
│   ├── test_defect_analyzer.py
│   ├── test_duplicate_detection.py
│   ├── test_log_analysis_no_logs.py
│   ├── test_log_analysis_stacktrace.py
│   ├── test_rag_retrieval.py
│   ├── test_remediation_agent.py
│   ├── test_root_cause_agent.py
│   └── test_triage_agent.py
│
├── Project Management/
│   ├── Agile_Template_v0.1.xls
│   ├── Defect_Tracker Template_v0.1.xlsx
│   └── Unit_Test_Plan_v0.1.xlsx
│
├── build_sample_rag.py
├── sample_bug.log
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

- Python
- Git
- Google Gemini API key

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

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your actual Gemini API key.

**Important:** Do not commit your `.env` file or expose your API key publicly.

## Building the Sample RAG Knowledge Base

The project includes a small sample historical defect dataset:

```text
data/historical/sample_historical_bugs.csv
```

The sample RAG builder uses:

- **Embedding Model:** `all-MiniLM-L6-v2`
- **Vector Database:** ChromaDB
- **Collection Name:** `historical_defects_balanced`
- **Embedding Dimensions:** 384

Run the sample database builder from the project root:

```bash
python build_sample_rag.py
```

The script loads the sample CSV, generates embeddings, and creates a persistent ChromaDB collection in:

```text
data/vector_db/
```

**Important:** The script deletes and recreates the existing `historical_defects_balanced` collection before inserting the sample records. Do not run it if you need to preserve an existing populated collection.

The repository does not include the complete historical datasets, generated embeddings, or the persistent vector database. Additional dataset preparation and embedding generation are required to build the larger knowledge base.

For dataset source information, see [`docs/dataset_sources.md`](docs/dataset_sources.md).

## Running the Application

From the project root, execute:

```bash
python -m streamlit run app/streamlit_app.py
```

Open the local URL displayed in the terminal. The default Streamlit address is:

```text
http://localhost:8501
```

## Running Tests

The project includes individual test scripts for the agents, orchestrator, defect analyzer, and RAG retrieval.

From the project root, run:

```powershell
$env:PYTHONPATH="."
```

Execute individual tests:

```bash
python tests/test_agent_orchestrator.py
python tests/test_defect_analyzer.py
python tests/test_triage_agent.py
python tests/test_duplicate_detection.py
python tests/test_log_analysis_stacktrace.py
python tests/test_log_analysis_no_logs.py
python tests/test_root_cause_agent.py
python tests/test_remediation_agent.py
python tests/test_rag_retrieval.py
```

## Limitations

- The repository includes a sample historical defect dataset, not the complete historical dataset.
- The larger RAG knowledge base requires separate dataset preparation, embedding generation, and vector database construction.
- Analysis results depend on the quality of submitted defect information, available historical context, and LLM responses.
- Gemini API availability, quotas, and rate limits may affect execution.

## License

See the [LICENSE](LICENSE) file for licensing information.