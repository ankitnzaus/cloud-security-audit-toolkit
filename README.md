# Cloud Security Audit Toolkit

A beginner-friendly Python command-line tool that checks simple cloud configuration files for common security issues.

This project is designed to be easy to understand in an interview while still looking practical and professional on GitHub.

This project was built to practise basic cloud security concepts.

## What it does

The tool reads JSON configuration files and flags issues such as:
- public storage buckets
- overly open security groups
- MFA disabled for IAM users
- logging disabled
- encryption disabled
- public database access enabled

It then prints a short report to the terminal and can optionally export the results to a JSON file.

## Why I built it

I wanted to create a simple security-focused project that reflects my interest in cloud, systems, and practical problem solving.

## Project structure

```
cloud-security-audit-toolkit/
├── README.md
├── requirements.txt
├── .gitignore
├── main.py
├── src/
│   └── audit_tool/
│       ├── __init__.py
│       ├── cli.py
│       ├── auditor.py
│       ├── loader.py
│       ├── models.py
│       └── report.py
├── sample_configs/
│   ├── insecure_environment.json
│   └── secure_environment.json
└── tests/
    └── test_auditor.py
```

## Example input format

The tool expects a JSON file like this:

```json
{
  "storage_buckets": [
    {"name": "public-assets", "public": true, "encrypted": false}
  ],
  "security_groups": [
    {"name": "web-sg", "open_ports": [22, 80, 443], "source": "0.0.0.0/0"}
  ],
  "iam_users": [
    {"username": "admin", "mfa_enabled": false}
  ],
  "databases": [
    {"name": "customer-db", "public_access": true, "encrypted": false}
  ],
  "logging": {"enabled": false}
}
```

## How to run

### 1. Create and activate a virtual environment

#### Windows
```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS/Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the audit

```bash
python main.py sample_configs/insecure_environment.json
```

### 4. Export results to JSON

```bash
python main.py sample_configs/insecure_environment.json --output results.json
```

## Example output

```text
Cloud Security Audit Report
===========================
Risk level: HIGH
Issues found: 7

[HIGH] Storage bucket 'public-assets' is publicly accessible.
[MEDIUM] Storage bucket 'public-assets' does not have encryption enabled.
[HIGH] Security group 'web-sg' exposes port 22 to the internet.
[HIGH] IAM user 'admin' does not have MFA enabled.
[HIGH] Database 'customer-db' allows public access.
[MEDIUM] Database 'customer-db' does not have encryption enabled.
[MEDIUM] Cloud logging is disabled.
```

## Running tests

```bash
pytest
```

## Future improvements

- support YAML input files
- add severity scoring with weights
- generate CSV/HTML reports
- add more cloud rules
- package the tool for pip install

## Interview-friendly explanation

This project is a simple Python CLI tool that simulates a basic cloud configuration audit. It reads a JSON file, checks it against a small set of security rules, and returns a report with issue severity. I kept the architecture modular by separating file loading, rule checking, and report generation so the project is easier to test and extend.
