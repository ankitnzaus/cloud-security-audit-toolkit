from src.audit_tool.models import AuditIssue, AuditReport


HIGH_RISK_PORTS = {22, 3389}


def audit_config(config: dict) -> AuditReport:
    issues: list[AuditIssue] = []

    for bucket in config.get("storage_buckets", []):
        if bucket.get("public", False):
            issues.append(
                AuditIssue(
                    severity="HIGH",
                    message=f"Storage bucket '{bucket.get('name', 'unknown')}' is publicly accessible.",
                )
            )
        if not bucket.get("encrypted", False):
            issues.append(
                AuditIssue(
                    severity="MEDIUM",
                    message=f"Storage bucket '{bucket.get('name', 'unknown')}' does not have encryption enabled.",
                )
            )

    for group in config.get("security_groups", []):
        source = group.get("source", "")
        for port in group.get("open_ports", []):
            if source == "0.0.0.0/0" and port in HIGH_RISK_PORTS:
                issues.append(
                    AuditIssue(
                        severity="HIGH",
                        message=f"Security group '{group.get('name', 'unknown')}' exposes port {port} to the internet.",
                    )
                )

    for user in config.get("iam_users", []):
        if not user.get("mfa_enabled", False):
            issues.append(
                AuditIssue(
                    severity="HIGH",
                    message=f"IAM user '{user.get('username', 'unknown')}' does not have MFA enabled.",
                )
            )

    for database in config.get("databases", []):
        if database.get("public_access", False):
            issues.append(
                AuditIssue(
                    severity="HIGH",
                    message=f"Database '{database.get('name', 'unknown')}' allows public access.",
                )
            )
        if not database.get("encrypted", False):
            issues.append(
                AuditIssue(
                    severity="MEDIUM",
                    message=f"Database '{database.get('name', 'unknown')}' does not have encryption enabled.",
                )
            )

    logging = config.get("logging", {})
    if not logging.get("enabled", False):
        issues.append(AuditIssue(severity="MEDIUM", message="Cloud logging is disabled."))

    risk_level = calculate_risk_level(issues)
    return AuditReport(issues=issues, risk_level=risk_level)


def calculate_risk_level(issues: list[AuditIssue]) -> str:
    high_count = sum(1 for issue in issues if issue.severity == "HIGH")
    medium_count = sum(1 for issue in issues if issue.severity == "MEDIUM")

    if high_count >= 3:
        return "HIGH"
    if high_count >= 1 or medium_count >= 3:
        return "MEDIUM"
    return "LOW"
