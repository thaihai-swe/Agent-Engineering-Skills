#!/usr/bin/env python3
# pylint: disable=invalid-name
"""Collect Pylint findings for a path and write a structured JSON report."""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path


EXCLUDED_DIR_NAMES = {
    ".git",
    ".hg",
    ".svn",
    ".tox",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    ".cache",
    ".venv",
    "venv",
    "env",
    "__pycache__",
    "node_modules",
    "dist",
    "build",
    "coverage",
    "htmlcov",
    "site-packages",
    ".eggs",
    "eggs",
}

GENERATED_SUFFIXES = (
    "_pb2.py",
    "_pb2_grpc.py",
    "_pb2.pyi",
)

CONFIG_CANDIDATES = (
    ".pylintrc",
    "pylintrc",
    "pyproject.toml",
    "setup.cfg",
    "tox.ini",
)


@dataclass
class ReportContext:
    """Metadata payload for report construction."""

    target: Path
    files: list[Path]
    issues: list[dict]
    rcfile: str | None
    version: str
    invocation: list[str]


def parse_args() -> argparse.Namespace:
    """Parse CLI options for the Pylint collector."""
    parser = argparse.ArgumentParser(
        description="Collect Pylint issues for a file or directory."
    )
    parser.add_argument(
        "target",
        nargs="?",
        default=".",
        help="Python file or directory to scan (default: current directory)",
    )
    parser.add_argument(
        "--output",
        help="Optional JSON output path. Prints to stdout when omitted.",
    )
    parser.add_argument(
        "--rcfile",
        help="Optional Pylint config path. Discovered automatically when omitted.",
    )
    parser.add_argument(
        "--jobs",
        default="0",
        help="Pylint jobs argument (default: 0, auto)",
    )
    return parser.parse_args()


def resolve_target(raw_target: str) -> Path:
    """Resolve and validate the given target path."""
    target = Path(raw_target).expanduser().resolve()
    if not target.exists():
        raise SystemExit(f"ERROR: target does not exist: {raw_target}")
    return target


def is_excluded_dir(path: Path) -> bool:
    """Check if the directory is an excluded cache, venv, or build path."""
    return any(part in EXCLUDED_DIR_NAMES for part in path.parts)


def is_generated_python(path: Path) -> bool:
    """Check if the python file is generated or migration artifact."""
    name = path.name
    if name.endswith(GENERATED_SUFFIXES):
        return True
    return "migrations" in path.parts and name != "__init__.py"


def iter_python_files(target: Path) -> list[Path]:
    """Find all relevant Python files within the target."""
    if target.is_file():
        if target.suffix != ".py":
            raise SystemExit(f"ERROR: target is not a Python file: {target}")
        return [target]

    files: list[Path] = []
    for path in sorted(target.rglob("*.py")):
        if is_excluded_dir(path.parent):
            continue
        if is_generated_python(path):
            continue
        files.append(path)
    return files


def discover_rcfile(target: Path, explicit: str | None) -> str | None:
    """Discover the active Pylint configuration file if one exists."""
    if explicit:
        rcfile = Path(explicit).expanduser().resolve()
        if not rcfile.is_file():
            raise SystemExit(f"ERROR: rcfile does not exist: {explicit}")
        return str(rcfile)

    search_roots = [target if target.is_dir() else target.parent, Path.cwd()]
    seen: set[Path] = set()
    for root in search_roots:
        current = root.resolve()
        while current not in seen:
            seen.add(current)
            for name in CONFIG_CANDIDATES:
                candidate = current / name
                if not candidate.is_file():
                    continue
                if name in {"pyproject.toml", "setup.cfg", "tox.ini"}:
                    text = candidate.read_text(encoding="utf-8", errors="replace")
                    if "[tool.pylint" not in text and "[pylint" not in text:
                        continue
                return str(candidate)
            if (current / ".git").exists() or current.parent == current:
                break
            current = current.parent
    return None


def find_pylint_command() -> list[str]:
    """Find the preferred Pylint command in the current environment."""
    python = shutil.which("python3") or shutil.which("python")
    if python:
        probe = subprocess.run(
            [python, "-m", "pylint", "--version"],
            check=False,
            capture_output=True,
            text=True,
        )
        if probe.returncode == 0:
            return [python, "-m", "pylint"]

    pylint = shutil.which("pylint")
    if pylint:
        return [pylint]

    raise SystemExit(
        "ERROR: pylint is not installed. Install it in the project environment, "
        "for example: python3 -m pip install pylint"
    )


def pylint_version(command: list[str]) -> str:
    """Extract Pylint version string."""
    result = subprocess.run(
        [*command, "--version"],
        check=False,
        capture_output=True,
        text=True,
    )
    first_line = (result.stdout or result.stderr).strip().splitlines()
    return first_line[0] if first_line else "unknown"


def run_pylint(
    command: list[str],
    files: list[Path],
    rcfile: str | None,
    jobs: str,
) -> tuple[list[dict], str, list[str]]:
    """Execute Pylint and return issues, stderr, and invocation command."""
    invocation = [
        *command,
        "-f",
        "json",
        "--jobs",
        jobs,
        "--score",
        "n",
        "--persistent",
        "n",
    ]
    if rcfile:
        invocation.extend(["--rcfile", rcfile])
    invocation.extend(str(path) for path in files)

    result = subprocess.run(
        invocation,
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode == 32:
        detail = (result.stderr or result.stdout).strip()
        raise SystemExit(f"ERROR: pylint usage error\n{detail}")

    payload = result.stdout.strip() or "[]"
    try:
        issues = json.loads(payload)
    except json.JSONDecodeError as exc:
        detail = (result.stderr or result.stdout).strip()
        raise SystemExit(
            f"ERROR: pylint did not return JSON: {exc}\n{detail}"
        ) from exc

    if not isinstance(issues, list):
        raise SystemExit("ERROR: pylint JSON payload is not a list")
    return issues, result.stderr.strip(), invocation


def relative_path(path_value: str, start: Path) -> str:
    """Return a relative string path if possible."""
    path = Path(path_value)
    try:
        return str(path.resolve().relative_to(start.resolve()))
    except ValueError:
        return str(path)


def normalize_issue(issue: dict, root: Path) -> tuple[dict, str, str, str]:
    """Normalize a raw Pylint JSON entry."""
    path = relative_path(str(issue.get("path", "")), root)
    symbol = str(issue.get("symbol") or "unknown")
    issue_type = str(issue.get("type") or "unknown")
    record = {
        "type": issue_type,
        "module": issue.get("module"),
        "obj": issue.get("obj"),
        "line": issue.get("line"),
        "column": issue.get("column"),
        "endLine": issue.get("endLine"),
        "endColumn": issue.get("endColumn"),
        "path": path,
        "symbol": symbol,
        "message": issue.get("message"),
        "message-id": issue.get("message-id"),
    }
    return record, issue_type, symbol, path


def build_report(context: ReportContext) -> dict:
    """Build the final structured report payload."""
    root = context.target if context.target.is_dir() else context.target.parent
    normalized = []
    by_type: Counter[str] = Counter()
    by_symbol: Counter[str] = Counter()
    by_file: Counter[str] = Counter()

    for issue in context.issues:
        record, issue_type, symbol, path = normalize_issue(issue, root)
        normalized.append(record)
        by_type[issue_type] += 1
        by_symbol[symbol] += 1
        by_file[path] += 1

    return {
        "metadata": {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "target": str(context.target),
            "file_count": len(context.files),
            "files": [relative_path(str(p), root) for p in context.files],
            "pylint_version": context.version,
            "rcfile": context.rcfile,
            "command": context.invocation,
            "cwd": os.getcwd(),
        },
        "summary": {
            "total": len(normalized),
            "by_type": dict(sorted(by_type.items())),
            "by_symbol": dict(by_symbol.most_common()),
            "by_file": dict(by_file.most_common()),
        },
        "issues": normalized,
    }


def write_or_print(report: dict, output_path_str: str | None) -> None:
    """Write report to file or print to stdout."""
    output = json.dumps(report, indent=2)
    if output_path_str:
        output_path = Path(output_path_str)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(output + "\n", encoding="utf-8")
        print(f"Wrote {output_path} ({report['summary']['total']} issues)")
    else:
        print(output)


def main() -> int:
    """CLI entrypoint for Pylint issue collection."""
    args = parse_args()
    target = resolve_target(args.target)
    files = iter_python_files(target)
    if not files:
        report = build_report(
            ReportContext(
                target=target,
                files=[],
                issues=[],
                rcfile=None,
                version="unused",
                invocation=[],
            )
        )
        report["metadata"]["note"] = "No Python files found in target."
        write_or_print(report, args.output)
        return 0

    command = find_pylint_command()
    rcfile = discover_rcfile(target, args.rcfile)
    issues, stderr, invocation = run_pylint(command, files, rcfile, args.jobs)
    report = build_report(
        ReportContext(
            target=target,
            files=files,
            issues=issues,
            rcfile=rcfile,
            version=pylint_version(command),
            invocation=invocation,
        )
    )
    if stderr:
        report["metadata"]["pylint_stderr"] = stderr

    write_or_print(report, args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
