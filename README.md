# ⚡ AI Defect Analysis System

### A RAG-Powered Multi-Agent System for Intelligent Software Bug Investigation

An AI-powered software defect investigation system that analyzes bug reports, examines technical logs, retrieves similar historical defects, and generates structured root-cause assessments and remediation recommendations.

The system combines **Retrieval-Augmented Generation (RAG)** with a **five-agent sequential architecture** to support software defect triage and investigation.

---

## 📌 Overview

Software development teams regularly deal with bug reports, application failures, exceptions, and stack traces. Manually classifying defects, finding similar historical issues, identifying potential root causes, and planning corrective actions can be time-consuming.

The AI Defect Analysis System aims to streamline this investigation process through specialized AI agents and historical defect retrieval.

Users can submit a bug description along with optional technical logs or stack traces. The system processes the submission through a sequence of agents and presents the findings through an interactive Streamlit dashboard.

## ✨ Key Features

- **Automated Defect Triage:** Classifies defects by category, severity, priority, affected component, and potential impact.
- **Duplicate Detection:** Retrieves and evaluates similar historical defects to identify possible duplicates and related issues.
- **Technical Log Analysis:** Examines error messages, exceptions, stack traces, file names, and line numbers when available.
- **Root Cause Investigation:** Correlates findings from multiple agents and historical evidence to identify confirmed, likely, or potential causes.
- **Remediation Recommendations:** Suggests corrective actions, testing strategies, and regression-prevention measures.
- **RAG-Based Historical Retrieval:** Uses semantic search to retrieve relevant historical software defects.
- **Interactive Dashboard:** Provides a Streamlit interface for submitting bugs, viewing analysis results, and exploring historical evidence.
- **Report Export:** Allows users to download the generated analysis report in JSON format.

## 🏗️ System Architecture

The application follows a sequential multi-agent workflow supported by a RAG knowledge base.

### Agent Workflow

| Stage | Agent | Responsibility |
|---|---|---|
| 1 | Triage Agent | Evaluates defect category, severity, priority, impact, and missing information. |
| 2 | Duplicate Detection Agent | Compares the submitted defect with retrieved historical candidates. |
| 3 | Log Analysis Agent | Extracts technical evidence from logs and stack traces. |
| 4 | Root Cause Agent | Correlates findings to assess the most plausible root cause. |
| 5 | Remediation Agent | Generates corrective recommendations and testing strategies. |

### Processing Flow

1. User submits a bug description and optional technical evidence.
2. The RAG module retrieves relevant historical defects from ChromaDB.
3. The five agents execute sequentially through the orchestrator.
4. Findings are passed between agents for further analysis.
5. The final results are displayed in the Streamlit dashboard.
6. The user can download the structured analysis report.

## 🔍 Retrieval-Augmented Generation (RAG)

The system uses historical software defect information to provide additional context during investigation.

**Knowledge Base Configuration**

| Component | Implementation |
|---|---|
| Vector Database | ChromaDB |
| Collection | `historical_defects_balanced` |
| Embedding Model | `all-MiniLM-L6-v2` |
| Embedding Dimensions | 384 |
| Similarity Metric | Cosine Similarity |
| Retrieval | Top-K semantic search |
| Configured Sources | Apache Bugzilla, Eclipse Issue Tracker, Mozilla Bugzilla |

The configured knowledge base is described in the application as containing **4,125 vectors** across the three sources.

Retrieved defects provide supporting evidence. Semantic similarity alone is not treated as proof that two defects have the same root cause.

## 🖥️ Application Interface

The Streamlit dashboard provides:

- Bug description and observed-behaviour input.
- Optional technical logs and stack-trace input.
- Sample bug presets for demonstrations.
- Support for uploading TXT, LOG, JSON, and CSV attachments.
- Multi-agent execution and progress display.
- Separate result sections for RAG evidence and all five agents.
- JSON report preview and download.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Large Language Model | Google Gemini (`gemini-3.5-flash-lite`) |
| AI Architecture | Multi-Agent Sequential Orchestration |
| Retrieval Technique | Retrieval-Augmented Generation (RAG) |
| Vector Database | ChromaDB |
| Embeddings | Sentence Transformers, `all-MiniLM-L6-v2` |
| Web Framework | Streamlit |
| Data Processing | Pandas, NumPy |
| Environment Management | Python-dotenv |
| Testing | Python unittest-based test modules |

## 📂 Project Structure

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
│   └── submissions/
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
│   ├── clean_dataset.py
│   ├── combine_datasets.py
│   ├── create_balanced_dataset.py
│   ├── create_balanced_chunks.py
│   ├── generate_balanced_embeddings.py
│   ├── build_balanced_vector_database.py
│   └── ...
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
├── .gitignore
├── requirements.txt
├── sample_bug.log
├── README.md
└── LICENSE
```

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.10 or later.
- Git.
- Google Gemini API key.
- Internet connection for API access and initial model downloads.

### 2. Clone the Repository

```bash
git clone https://github.com/charmithaa60-glitch/AI-Defect-Analysis-System.git

cd AI-Defect-Analysis-System
```

### 3. Create a Virtual Environment

**Windows PowerShell**

```powershell
python -m venv venv

.\venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python -m venv venv

source venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key.

**Important:** Never upload your `.env` file or expose your API key in source code.

### 6. Prepare the RAG Knowledge Base

The application expects a persistent ChromaDB collection named:

```text
historical_defects_balanced
```

The repository contains scripts for dataset preparation, chunk creation, embedding generation, and vector database construction.

The vector database builder expects the generated file:

```text
data/processed/embeddings/balanced_bug_embeddings.jsonl
```

Run the knowledge-base preparation workflow using the required source datasets and generated intermediate files before building the vector database.

To build the persistent ChromaDB collection once the embedding file is available:

```powershell
$env:PYTHONPATH="."

python knowledge_base/build_balanced_vector_database.py
```

**Note:** Generated embeddings, processed datasets, and the persistent vector database are not included in this repository. The RAG retrieval module requires the collection to exist before it can retrieve historical defects. Refer to `docs/dataset_sources.md` for dataset information.

### 7. Run the Application

From the project root:

```bash
python -m streamlit run app/streamlit_app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🧪 Testing

Set the Python module search path:

**Windows PowerShell**

```powershell
$env:PYTHONPATH="."
```

Run the test modules:

```bash
python tests/test_agent_orchestrator.py

python tests/test_triage_agent.py

python tests/test_duplicate_detection.py

python tests/test_log_analysis_stacktrace.py

python tests/test_log_analysis_no_logs.py

python tests/test_root_cause_agent.py

python tests/test_remediation_agent.py

python tests/test_defect_analyzer.py

python tests/test_rag_retrieval.py
```

Some tests may require a configured Gemini API key and an available RAG knowledge base.

## 🔐 Responsible Analysis

The system is designed to distinguish observed technical evidence from AI-generated hypotheses.

- Historical similarity does not establish duplicate status.
- Root-cause conclusions depend on the quality of available evidence.
- Missing logs and technical details are identified where applicable.
- Remediation suggestions should be reviewed and validated by developers before implementation.

The system assists software defect investigation; its AI-generated assessments are not guaranteed diagnoses or automatic code fixes.

## 📄 License

This project is distributed under the MIT License. See the [LICENSE](LICENSE) file for details.
