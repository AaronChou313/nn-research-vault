#!/usr/bin/env python3
"""Validate catalog integrity and report/source consistency."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "data" / "works.json"
REQUIRED = {
    "id", "name", "title", "year", "date_label", "branch", "type",
    "source", "paper_url", "paper_status", "summary_zh", "parent_ids",
    "child_ids", "report",
}
BRANCHES = {"nn", "llm", "vlm", "vln", "vla", "wm"}
TYPES = {"milestone", "major", "improvement", "benchmark", "system"}
STATUSES = {"verified", "partial", "no_public_paper", "needs_update"}


def seed_ids() -> set[str]:
    text = (ROOT / "ai-research-browser-tree.md").read_text(encoding="utf-8")
    return set(re.findall(r"\*\*[^*]+\*\*<br>`([^`]+)`", text))


def main() -> int:
    payload = json.loads(CATALOG.read_text(encoding="utf-8"))
    works = payload.get("works", [])
    errors: list[str] = []
    warnings: list[str] = []
    ids = [work.get("id") for work in works]
    id_set = set(ids)
    if len(ids) != len(id_set):
        errors.append("duplicate work ids")
    missing_seed = seed_ids() - id_set
    if missing_seed:
        errors.append(f"missing seed ids: {sorted(missing_seed)}")

    for work in works:
        work_id = work.get("id", "<missing>")
        missing = REQUIRED - work.keys()
        if missing:
            errors.append(f"{work_id}: missing fields {sorted(missing)}")
        if not re.fullmatch(r"[a-z][a-z0-9]*", work_id):
            errors.append(f"{work_id}: id must be lowercase alphanumeric")
        if work.get("branch") not in BRANCHES:
            errors.append(f"{work_id}: invalid branch")
        if work.get("type") not in TYPES:
            errors.append(f"{work_id}: invalid type")
        if work.get("paper_status") not in STATUSES:
            errors.append(f"{work_id}: invalid paper_status")
        if work.get("source") not in {"seed", "supplemented"}:
            errors.append(f"{work_id}: invalid source")
        if not str(work.get("paper_url", "")).startswith(("https://", "http://")):
            errors.append(f"{work_id}: invalid paper URL")
        if work.get("code_url") and not work["code_url"].startswith("https://github.com/"):
            warnings.append(f"{work_id}: code URL is not GitHub")
        unknown_parents = set(work.get("parent_ids", [])) - id_set
        if unknown_parents:
            errors.append(f"{work_id}: unknown parents {sorted(unknown_parents)}")
        report = ROOT / work.get("report", "")
        if not report.is_file():
            errors.append(f"{work_id}: missing report {report}")
            continue
        expected = ROOT / "reports" / work["branch"] / f"{work_id}.md"
        if report != expected:
            errors.append(f"{work_id}: report path does not match id/branch")
        body = report.read_text(encoding="utf-8")
        for heading in ("## 核心方法", "## 实验与论文结论", "## 局限与争议", "## 复现要点", "## 一手来源"):
            if heading not in body:
                errors.append(f"{work_id}: report missing {heading}")
        if work["paper_url"] not in body:
            errors.append(f"{work_id}: report missing paper URL")
        if work.get("code_url") and work["code_url"] not in body:
            errors.append(f"{work_id}: report missing code URL")

    report_paths = {str((ROOT / work["report"]).resolve()) for work in works}
    for report in (ROOT / "reports").glob("*/*.md"):
        if str(report.resolve()) not in report_paths:
            warnings.append(f"orphan report: {report.relative_to(ROOT)}")

    print(f"works={len(works)} seed={sum(w['source']=='seed' for w in works)} supplemented={sum(w['source']=='supplemented' for w in works)}")
    print(f"errors={len(errors)} warnings={len(warnings)}")
    for item in errors:
        print(f"ERROR {item}")
    for item in warnings:
        print(f"WARN  {item}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
