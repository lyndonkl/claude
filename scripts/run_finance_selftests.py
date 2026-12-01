#!/usr/bin/env python3
"""Run bundled finance selftests from disposable copies, without model access."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


SCRIPTS = (
    "cost-of-capital-toolkit/resources/costofcapital.py",
    "cost-of-capital-toolkit/resources/reference_data.py",
    "dcf-valuation-engine/resources/dcf.py",
    "debt-design/resources/macrosensitivity.py",
    "financial-statement-normalization/resources/normalize.py",
    "monte-carlo-valuation/resources/simulate.py",
    "option-valuation-toolkit/resources/options.py",
    "payout-policy-analysis/resources/payout.py",
    "project-investment-analysis/resources/project.py",
    "relative-valuation-toolkit/resources/multiples.py",
    "special-situation-models/resources/special.py",
)


def check_report(report):
    """Reject empty, contradictory, or non-test JSON even when exit status is zero."""
    if not isinstance(report, dict):
        raise ValueError("selftest output must be a JSON object")
    for key in ("total", "passed", "failed"):
        if type(report.get(key)) is not int or report[key] < 0:
            raise ValueError(f"invalid {key} count")
    rows = report.get("results")
    if not isinstance(rows, list) or not rows or len(rows) != report["total"]:
        raise ValueError("results must be nonempty and match total")
    if any(not isinstance(row, dict) or type(row.get("pass")) is not bool for row in rows):
        raise ValueError("every result must contain a boolean pass field")
    passed = sum(row["pass"] for row in rows)
    if passed != report["passed"] or len(rows) - passed != report["failed"]:
        raise ValueError("result counts disagree with pass fields")
    return report


def run_suites(repo_root, timeout=60, scripts=SCRIPTS):
    results = []
    with tempfile.TemporaryDirectory(prefix="claude-finance-selftests-") as scratch:
        scratch = Path(scratch)
        # Preserve sibling layout: Monte Carlo and special situations load the DCF engine.
        for skill in sorted({path.split("/")[0] for path in scripts}):
            source = Path(repo_root) / "skills" / skill
            if source.is_dir():
                shutil.copytree(source, scratch / "skills" / skill,
                                ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for script in scripts:
            item = {"script": script, "status": "failed"}
            try:
                run = subprocess.run(
                    [sys.executable, str(scratch / "skills" / script), "selftest"],
                    cwd=scratch, capture_output=True, text=True, timeout=timeout,
                )
                item["exit_code"] = run.returncode
                if run.stderr:
                    item["stderr"] = run.stderr
                report = check_report(json.loads(run.stdout))
                item.update({key: report[key] for key in ("total", "passed", "failed")})
                item["failures"] = [row for row in report["results"] if not row["pass"]]
                if run.returncode == 0 and report["failed"] == 0:
                    item["status"] = "passed"
                elif run.returncode != 0:
                    item["error"] = "selftest process exited nonzero"
            except subprocess.TimeoutExpired:
                item["error"] = f"selftest exceeded {timeout} seconds"
            except (OSError, ValueError) as error:
                item["error"] = str(error)
            results.append(item)
    return {
        "suites": results,
        "suite_count": len(results),
        "passed_suites": sum(item["status"] == "passed" for item in results),
        "total_checks": sum(item.get("total", 0) for item in results),
        "passed_checks": sum(item.get("passed", 0) for item in results),
        "failed_checks": sum(item.get("failed", 0) for item in results),
        "ok": bool(results) and all(item["status"] == "passed" for item in results),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--timeout", type=float, default=60, help="seconds per suite")
    parser.add_argument("--output", type=Path, help="also save the JSON report here")
    args = parser.parse_args(argv)
    if args.timeout <= 0:
        parser.error("--timeout must be positive")
    report = run_suites(args.repo_root.resolve(), args.timeout)
    text = json.dumps(report, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(text)
    print(text, end="")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
