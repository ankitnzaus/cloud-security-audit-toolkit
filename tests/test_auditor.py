from src.audit_tool.auditor import audit_config, calculate_risk_level
from src.audit_tool.models import AuditIssue


def test_insecure_config_finds_expected_issue_types():
    config = {
        "storage_buckets": [{"name": "bucket-1", "public": True, "encrypted": False}],
        "security_groups": [{"name": "sg-1", "open_ports": [22], "source": "0.0.0.0/0"}],
        "iam_users": [{"username": "admin", "mfa_enabled": False}],
        "databases": [{"name": "db-1", "public_access": True, "encrypted": False}],
        "logging": {"enabled": False},
    }

    report = audit_config(config)

    assert report.risk_level == "HIGH"
    assert len(report.issues) == 7


def test_secure_config_has_low_risk_and_no_issues():
    config = {
        "storage_buckets": [{"name": "bucket-1", "public": False, "encrypted": True}],
        "security_groups": [{"name": "sg-1", "open_ports": [443], "source": "10.0.0.0/16"}],
        "iam_users": [{"username": "user-1", "mfa_enabled": True}],
        "databases": [{"name": "db-1", "public_access": False, "encrypted": True}],
        "logging": {"enabled": True},
    }

    report = audit_config(config)

    assert report.risk_level == "LOW"
    assert report.issues == []


def test_calculate_risk_level_medium_case():
    issues = [
        AuditIssue(severity="HIGH", message="Issue 1"),
        AuditIssue(severity="MEDIUM", message="Issue 2"),
    ]

    assert calculate_risk_level(issues) == "MEDIUM"
