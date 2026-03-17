from dataclasses import dataclass


@dataclass
class AuditIssue:
    severity: str
    message: str


@dataclass
class AuditReport:
    issues: list[AuditIssue]
    risk_level: str
