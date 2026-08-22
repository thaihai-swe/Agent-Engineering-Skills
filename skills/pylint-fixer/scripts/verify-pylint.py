#!/usr/bin/env python3
# pylint: disable=invalid-name
"""Compare two Pylint collector reports and summarize the fix pass."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path


def parse_args() -> argparse.Namespace:
    """Parse CLI options for the Pylint report comparator."""
    parser = argparse.ArgumentParser(
        description="Compare baseline and current Pylint collector reports."
    )
    parser.add_argument("--baseline", required=True, help="Baseline JSON report")
    parser.add_argument("--current", required=True, help="Current JSON report")
    return parser.parse_args()


def load_report(path_value: str) -> dict:
    """Load and validate a Pylint collector JSON report."""
    path = Path(path_value)
    if not path.is_file():
        raise SystemExit(f"ERROR: report does not exist: {path_value}")
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"ERROR: invalid JSON in {path_value}: {exc}") from exc
    if not isinstance(payload, dict) or "issues" not in payload:
        raise SystemExit(f"ERROR: {path_value} is not a collector report")
    return payload


def issue_key(issue: dict) -> tuple:
    """Build a unique key for a Pylint issue."""
    return (
        str(issue.get("path")),
        str(issue.get("symbol")),
        issue.get("line"),
        issue.get("column"),
        str(issue.get("message")),
    )


def symbol_counts(issues: list[dict]) -> Counter[str]:
    """Count issue symbols."""
    return Counter(str(issue.get("symbol") or "unknown") for issue in issues)


def print_symbol_group(title: str, issues: list[dict]) -> None:
    """Print a grouped list of remaining or newly introduced issue symbols."""
    if not issues:
        return
    print(f"{title}:")
    for symbol, count in symbol_counts(issues).most_common():
        print(f"  {symbol}: {count}")
    print()


def main() -> int:
    """Compare two reports and print the remaining Pylint issue status."""
    args = parse_args()
    baseline = load_report(args.baseline)
    current = load_report(args.current)

    baseline_issues = list(baseline.get("issues") or [])
    current_issues = list(current.get("issues") or [])
    baseline_keys = {issue_key(issue) for issue in baseline_issues}

    remaining = [issue for issue in current_issues if issue_key(issue) in baseline_keys]
    introduced = [issue for issue in current_issues if issue_key(issue) not in baseline_keys]
    fixed_count = max(len(baseline_issues) - len(remaining), 0)

    print(f"Baseline issues: {len(baseline_issues)}")
    print(f"Current issues:  {len(current_issues)}")
    print(f"Fixed:           {fixed_count}")
    print(f"Remaining:       {len(current_issues)}")
    print(f"Newly introduced:{len(introduced)}")
    print()

    current_by_type = current.get("summary", {}).get("by_type", {})
    if current_by_type:
        print("Current by type:")
        for issue_type, count in sorted(current_by_type.items()):
            print(f"  {issue_type}: {count}")
        print()

    print_symbol_group("Remaining symbols", current_issues)
    print_symbol_group("Newly introduced symbols", introduced)

    if current_issues or introduced:
        return 1

    print("Pylint scan is clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
