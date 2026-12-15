# AI Defect Analysis System

**A RAG-Powered Multi-Agent System for Software Bug Investigation**

An AI-powered software defect investigation system that uses specialized AI agents to analyze bug reports, examine technical logs, identify similar historical defects, investigate potential root causes, and suggest remediation strategies.

Built with Python, Google Gemini, ChromaDB, Sentence Transformers, and Streamlit.

---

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

---

## About the Project

Software defect investigation involves multiple activities, including understanding bug reports, assessing severity, examining error logs, identifying related issues, and determining possible corrective actions.

The AI Defect Analysis System brings these activities together through a sequential multi-agent workflow.

Users can submit a software bug description along with optional technical logs or stack traces. The system processes the submission through five specialized agents and presents the analysis through an interactive Streamlit interface.

## Features

- **Automated Defect Triage:** Assesses defect category, affected component, severity, priority, potential impact, and missing information.
- **Duplicate Detection:** Retrieves semantically similar historical defects and evaluates potential duplicate issues.
- **Technical Log Analysis:** Examines available error messages, exceptions, and stack traces.
- **Root Cause Investigation:** Correlates findings from previous agents to assess potential root causes.
- **Remediation Recommendations:** Generates suggested corrective actions and testing strategies.
- **Historical Defect Retrieval:** Uses semantic search to retrieve relevant records from a ChromaDB vector database.
- **Interactive Dashboard:** Provides an interface for submitting bug reports and reviewing agent findings.

## System Architecture

The application uses a sequential multi-agent architecture coordinated by an agent orchestrator.

### Agent Workflow

| Agent | Responsibility |
|---|---|
| Triage Agent | Performs initial defect classification and severity and priority assessment. |
| Duplicate Detection Agent | Retrieves and evaluates similar historical defect records. |
| Log Analysis Agent | Examines technical logs and stack-trace information. |
| Root Cause Agent | Correlates findings to assess potential root causes. |
| Remediation Agent | Generates corrective recommendations and testing suggestions. |

### Workflow

1. **Bug Submission:** The user provides a defect description and optional technical evidence.
2. **Initial Triage:** The Triage Agent evaluates the submitted defect.
3. **Historical Retrieval:** The Duplicate Detection Agent retrieves similar defects using semantic search.
4. **Log Investigation:** The Log Analysis Agent examines available technical evidence.
5. **Root Cause Assessment:** The Root Cause Agent correlates the findings.
6. **Remediation:** The Remediation Agent generates recommendations.
7. **Results:** The orchestrator collects the agent outputs for presentation.

The agents execute sequentially, with findings passed to subsequent agents.

### RAG Pipeline

The historical retrieval component uses the following process:

1. Convert the defect description into an embedding.
2. Search the ChromaDB collection for similar records.
3. Retrieve the top matching historical defects.
4. Provide the retrieved candidates to the Duplicate Detection Agent for further evaluation.

**Important:** Semantic similarity indicates related content; it does not establish that two defects have the same underlying cause.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Large Language Model | Google Gemini |
| Model Configuration | `gemini-3.5-flash-lite` |
| AI Architecture | Multi-Agent Sequential Orchestration |
| Retrieval Technique | Retrieval-Augmented Generation (RAG) |
| Vector Database | ChromaDB |
| Embedding Model | `all-MiniLM-L6-v2` |
| Application Framework | Streamlit |
| Data Processing | Pandas, NumPy |
| Environment Configuration | Python-dotenv |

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
│   ├── submissions/
│   └── vector_db/
│
├── docs/
│   ├── AI-DEFECT-ANALYSIS-SYSTEM.docx
│   ├── System Architecture.png
│   └── dataset_sources.md
│
├── knowledge_base/
│   ├── rag/
│   │   ├── context_builder.py
│   │   └── retriever.py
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
│
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or later.
- Git.
- Google Gemini API key.
- Internet connection for API access and initial model downloads.

### 1. Clone the Repository

```bash
git clone https://github.com/charmithaa60-glitch/AI-Defect-Analysis-System.git

cd AI-Defect-Analysis-System
```

### 2. Create a Virtual Environment

**Windows:**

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
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your actual API key.

Keep the `.env` file private and do not commit API credentials to the repository.

## RAG Knowledge Base Setup

The application expects a ChromaDB collection named:

```text
historical_defects_balanced
```

The repository includes scripts for preparing historical defect data, generating embeddings, and constructing the vector database.

The balanced vector database builder expects the following generated file:

```text
data/processed/embeddings/balanced_bug_embeddings.jsonl
```

To prepare the larger knowledge base:

1. Obtain the required historical datasets.
2. Place the source files in the expected directories.
3. Run the dataset standardization and preparation scripts.
4. Generate the defect chunks and embeddings.
5. Build the ChromaDB collection.

Once the embedding file is available, run:

```powershell
$env:PYTHONPATH="."

python knowledge_base/build_balanced_vector_database.py
```

**Dataset availability:** The repository contains a small sample historical dataset with six defect records. The larger source datasets, generated embedding files, and complete persistent vector database are not included.

Refer to [`docs/dataset_sources.md`](docs/dataset_sources.md) for dataset information.

## Running the Application

From the project root directory, execute:

```bash
python -m streamlit run app/streamlit_app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

Submit a bug description and provide optional technical evidence to start the investigation.

## Testing

The repository contains test modules for the agents, orchestrator, log analysis, and RAG retrieval.

To run the tests, configure the Python module path in Windows PowerShell:

```powershell
$env:PYTHONPATH="."
```

Run individual test modules using:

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

Some tests require a valid Gemini API key and an initialized RAG knowledge base.

## Limitations

- The accuracy of historical retrieval depends on the available defect records in the vector database.
- AI-generated root-cause assessments are suggestions and require technical verification.
- Semantic similarity does not guarantee that two defect reports have the same cause.
- The larger historical datasets and generated vector database must be prepared separately.
- Gemini API availability and response times depend on the external service.

---

## License

See the [LICENSE](LICENSE) file for licensing information.