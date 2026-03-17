import json
from dataclasses import asdict

from src.audit_tool.models import AuditReport


def print_report(report: AuditReport) -> None:
    print("Cloud Security Audit Report")
    print("=" * 27)
    print(f"Risk level: {report.risk_level}")
    print(f"Issues found: {len(report.issues)}")
    print()

    if not report.issues:
        print("No issues found.")
        return

    for issue in report.issues:
        print(f"[{issue.severity}] {issue.message}")


def export_report(report: AuditReport, output_path: str) -> None:
    data = {
        "risk_level": report.risk_level,
        "issue_count": len(report.issues),
        "issues": [asdict(issue) for issue in report.issues],
    }

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)
