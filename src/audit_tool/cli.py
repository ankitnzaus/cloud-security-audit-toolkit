import argparse

from src.audit_tool.auditor import audit_config
from src.audit_tool.loader import load_config
from src.audit_tool.report import export_report, print_report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Audit a JSON cloud configuration file for basic security issues."
    )
    parser.add_argument("config_file", help="Path to the JSON config file")
    parser.add_argument(
        "--output",
        help="Optional path to export the audit report as JSON",
        default=None,
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    config = load_config(args.config_file)
    report = audit_config(config)
    print_report(report)

    if args.output:
        export_report(report, args.output)
        print()
        print(f"Report exported to {args.output}")
