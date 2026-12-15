# AI Defect Analysis System

A RAG-powered multi-agent system for analyzing software defects, retrieving similar historical issues, investigating error logs, identifying potential root causes, and generating remediation suggestions.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
- [Building the Sample RAG Knowledge Base](#building-the-sample-rag-knowledge-base)
- [Running the Application](#running-the-application)
- [Using the Application](#using-the-application)
- [Running Tests](#running-tests)
- [Limitations](#limitations)
- [License](#license)

## Overview

The AI Defect Analysis System combines Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), and a sequential multi-agent architecture to assist in software defect investigation.

A submitted defect report is processed by five specialized agents. Each agent handles a specific stage of the investigation, from initial defect triage to remediation planning.

The system uses:

- **Google Gemini** for LLM-based analysis.
- **ChromaDB** for persistent vector storage.
- **Sentence Transformers** for generating text embeddings.
- **Streamlit** for the interactive web interface.

Historical defect retrieval is handled by the Duplicate Detection Agent, which searches the available knowledge base for semantically similar defect records.

## Features

- **Automated Defect Triage:** Analyzes submitted defect descriptions and performs initial classification.
- **Duplicate Detection:** Retrieves semantically similar historical defect records using vector search.
- **RAG-Based Retrieval:** Provides historical defect context to support duplicate investigation.
- **Error Log Analysis:** Examines technical logs, exceptions, and stack traces.
- **Root Cause Investigation:** Uses available defect information and previous agent outputs to investigate potential causes.
- **Remediation Suggestions:** Generates corrective action suggestions and testing considerations.
- **Multi-Agent Orchestration:** Coordinates five specialized agents through a centralized orchestrator.
- **File Attachments:** Supports TXT, LOG, JSON, and CSV text-based attachments through the Streamlit interface.
- **Analysis Report Export:** Allows users to download the analysis results as a JSON file.
- **Performance Monitoring:** Records agent execution timings and Gemini API request/retry information.

## System Architecture

The system follows a sequential five-agent workflow coordinated by a centralized orchestrator.

### Architecture Diagram

![System Architecture](docs/System%20Architecture.png)

### Agent Workflow

```text
             Defect Report
                   |
                   v
           +---------------+
           | Triage Agent  |
           +---------------+
                   |
                   v
       +-------------------------+
       | Duplicate Detection     |
       | Agent                   |
       |                         |
       | RAG Retrieval           |
       | ChromaDB Vector Search  |
       +-------------------------+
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
             Final Results
```

### Agent Responsibilities

| Agent | Responsibility |
|---|---|
| Triage Agent | Performs initial defect analysis and classification. |
| Duplicate Detection Agent | Retrieves and evaluates similar historical defects using RAG. |
| Log Analysis Agent | Examines error logs, exceptions, and stack traces. |
| Root Cause Agent | Investigates potential causes using available analysis results. |
| Remediation Agent | Generates corrective action suggestions and testing considerations. |

The `agents/agent_orchestrator.py` module coordinates the execution of all five agents.

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python |
| Large Language Model | Google Gemini |
| Agent Architecture | Sequential Multi-Agent Workflow |
| Retrieval Approach | Retrieval-Augmented Generation (RAG) |
| Vector Database | ChromaDB |
| Embedding Framework | Sentence Transformers |
| Embedding Model | `all-MiniLM-L6-v2` |
| Embedding Dimensions | 384 |
| Web Application | Streamlit |
| Data Processing | Pandas, NumPy |
| Environment Configuration | python-dotenv |

## Project Structure

```text
AI-Defect-Analysis-System/
│
├── agents/
│   ├── agent_orchestrator.py
│   ├── triage_agent.py
│   ├── duplicate_detection_agent.py
│   ├── log_analysis_agent.py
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

Follow these steps to clone the repository and run the application locally.

### Prerequisites

- Python installed on your system.
- Git.
- A Google Gemini API key.
- Internet connectivity for installing dependencies and accessing the Gemini API.

### 1. Clone the Repository

```bash
git clone https://github.com/charmithaa60-glitch/AI-Defect-Analysis-System.git

cd AI-Defect-Analysis-System
```

### 2. Create a Virtual Environment

**Windows (PowerShell)**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API Key

Create a `.env` file in the root directory of the project.

Add the following:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your actual API key.

**Important:** Keep your API key private. The `.env` file is excluded from Git tracking.

## Building the Sample RAG Knowledge Base

The repository includes a small sample historical defect dataset:

```text
data/historical/sample_historical_bugs.csv
```

The sample RAG builder uses the following configuration:

| Configuration | Value |
|---|---|
| Embedding Model | `all-MiniLM-L6-v2` |
| Embedding Dimensions | 384 |
| Vector Database | ChromaDB |
| Collection Name | `historical_defects_balanced` |
| Distance Metric | Cosine |

### Build the Sample Database

From the project root, execute:

```bash
python build_sample_rag.py
```

The script:

1. Loads the sample historical defect CSV.
2. Generates text embeddings using Sentence Transformers.
3. Creates a persistent ChromaDB collection.
4. Stores the defect records and their embeddings.

The generated vector database is stored in:

```text
data/vector_db/
```

**Important:** The sample builder deletes and recreates the existing `historical_defects_balanced` collection before inserting the sample records. Running it will replace the contents of that collection.

The repository does not include the complete historical datasets, generated embeddings, or the persistent vector database.

Building a larger knowledge base requires separate dataset preparation, embedding generation, and vector database construction.

For additional dataset information, refer to [`docs/dataset_sources.md`](docs/dataset_sources.md).

## Running the Application

After configuring the API key and building the sample knowledge base, start the Streamlit application:

```bash
python -m streamlit run app/streamlit_app.py
```

Once the application starts, open the local URL displayed in the terminal.

Default address:

```text
http://localhost:8501
```

## Using the Application

### 1. Submit a Defect Report

Enter a description of the software defect, including observed behavior and relevant details.

### 2. Add Technical Evidence

Optionally provide error logs, exception messages, or stack traces.

The application also supports TXT, LOG, JSON, and CSV attachments.

### 3. Select a Sample Preset

Use the available demonstration presets to populate example defect descriptions and logs.

### 4. Execute the Analysis

Click **Execute Multi-Agent Defect Analysis Pipeline** to start the sequential agent workflow.

### 5. Review the Results

The application displays the analysis in separate sections:

- RAG Evidence
- Triage Agent
- Duplicate Detection
- Log Analysis
- Root Cause
- Remediation Plan
- Export Report

### 6. Export the Results

Use the JSON download option in the Export Report tab to save the analysis results.

## Running Tests

The repository contains individual test scripts for the agents, orchestrator, defect analyzer, and RAG retrieval.

From the project root, configure the Python module path.

**Windows PowerShell:**

```powershell
$env:PYTHONPATH="."
```

Run individual test scripts:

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

These commands execute the individual test scripts; successful execution should be verified in your environment.

## Limitations

- The repository includes a sample historical defect dataset, not the complete historical dataset.
- The larger RAG knowledge base requires separate dataset preparation, embedding generation, and vector database construction.
- Retrieval results depend on the historical records available in the configured ChromaDB collection.
- Analysis quality depends on the submitted defect information, available historical context, and LLM responses.
- Gemini API availability, quotas, and rate limits may affect execution.
- The generated root cause and remediation outputs are AI-assisted suggestions and should be reviewed before implementation.

## License

See the [LICENSE](LICENSE) file for licensing information.
