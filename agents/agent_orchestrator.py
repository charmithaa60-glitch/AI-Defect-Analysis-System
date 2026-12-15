
import time
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent.parent

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from agents.triage_agent import triage_bug
from agents.duplicate_detection_agent import detect_duplicate
from agents.log_analysis_agent import analyze_logs
from agents.root_cause_agent import analyze_root_cause
from agents.remediation_agent import generate_remediation


class AgentOrchestrator:

    def __init__(self):
        print("=" * 75)
        print("AI DEFECT ANALYSIS SYSTEM")
        print("AGENT ORCHESTRATOR INITIALIZED")
        print("=" * 75)

    def analyze(self, bug_description, technical_logs=""):

        if not bug_description.strip():
            raise ValueError("Bug description cannot be empty.")

        timings = {}

        def run_agent(name, function, *args, **kwargs):
            print(f"\nStarting {name}...")
            start = time.perf_counter()

            result = function(*args, **kwargs)

            elapsed = time.perf_counter() - start
            timings[name] = round(elapsed, 2)

            print(f"{name} completed in {elapsed:.2f}s")
            return result

        triage_result = run_agent(
            "Triage Agent", triage_bug, bug_description
        )
        triage_findings = triage_result["triage"]

        duplicate_result = run_agent(
            "Duplicate Detection Agent",
            detect_duplicate,
            bug_description,
            top_k=5
        )
        duplicate_findings = duplicate_result["duplicate_assessment"]

        log_result = run_agent(
            "Log Analysis Agent",
            analyze_logs,
            bug_description,
            technical_logs
        )
        log_findings = log_result["log_analysis"]

        root_cause_result = run_agent(
            "Root Cause Agent",
            analyze_root_cause,
            bug_description,
            triage_findings=triage_findings,
            log_findings=log_findings,
            duplicate_findings=duplicate_findings
        )
        root_cause_findings = root_cause_result["root_cause_analysis"]

        remediation_result = run_agent(
            "Remediation Agent",
            generate_remediation,
            bug_description,
            triage_findings=triage_findings,
            log_findings=log_findings,
            duplicate_findings=duplicate_findings,
            root_cause_findings=root_cause_findings
        )
        remediation_findings = remediation_result["remediation"]

        print("\n" + "=" * 50)
        print("AGENT EXECUTION TIME")
        print("=" * 50)

        for agent, duration in timings.items():
            print(f"{agent}: {duration}s")

        print(f"Total agent time: {sum(timings.values()):.2f}s")

        return {
            "bug_description": bug_description,
            "technical_logs": technical_logs,
            "triage": triage_findings,
            "duplicate_detection": duplicate_findings,
            "rag_candidates": duplicate_result.get("candidates", []),
            "log_analysis": log_findings,
            "root_cause": root_cause_findings,
            "remediation": remediation_findings,
            "agent_timings": timings
        }


def run_defect_analysis(bug_description, technical_logs=""):
    orchestrator = AgentOrchestrator()
    return orchestrator.analyze(bug_description, technical_logs)
