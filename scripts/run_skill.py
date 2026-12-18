#!/usr/bin/env python3
"""Python runner and input validator for dat-bi-dashboard-storytelling."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "208",
  "slug": "dat-bi-dashboard-storytelling",
  "title": "Designing Executive BI Dashboards That Drive Decisions",
  "description": "Architects executive and operational BI dashboards with clear visual hierarchy, contextual comparisons, and action thresholds so decision-makers grasp performance in under 30 seconds.",
  "category": "Data Analytics & Spreadsheets",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Audience & Cadence",
      "detail": "Who uses the dashboard (CEO, VP Sales, Ops Lead) and how often (daily, weekly, monthly)."
    },
    {
      "field": "Core Decisions Supported",
      "detail": "Top 3-5 questions or actions the user must take after viewing."
    },
    {
      "field": "KPIs and Dimensions",
      "detail": "Approved metrics, targets/budgets, and primary filter dimensions."
    },
    {
      "field": "BI Platform Constraints",
      "detail": "Target tool (Power BI, Tableau, Looker, Metabase) and screen size."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Define Audience Decisions and Scope",
      "actions": [
        "Interview or map the 3-5 concrete decisions the dashboard supports and remove any chart that does not inform one.",
        "Limit each dashboard page to 1 clear theme and at most 6-9 visual components."
      ]
    },
    {
      "stepTitle": "Design Top-Row KPI Summary Cards",
      "actions": [
        "Place 3-5 primary KPIs across the top with current value, % variance vs target/prior period, and a compact sparkline.",
        "Use consistent directional color coding (green = favorable, red = unfavorable, accounting for metrics where lower is better like Churn or Latency)."
      ]
    },
    {
      "stepTitle": "Structure Middle-Row Driver & Trend Visuals",
      "actions": [
        "Pair each headline KPI with a time-series trend (showing target line) and a ranked breakdown by key segment.",
        "Sort bar charts by value (descending) rather than alphabetically unless natural ordering exists."
      ]
    },
    {
      "stepTitle": "Configure Interactive Filters and Detail Tables",
      "actions": [
        "Place global filters (Date Range, Region, Segment) consistently in the top bar or left rail with sensible defaults.",
        "Put granular exception tables at the bottom, pre-sorted by largest variance or impact."
      ]
    },
    {
      "stepTitle": "Audit Visual Clarity and Load Performance",
      "actions": [
        "Remove chart junk: redundant legends, 3D effects, rotated labels, and unnecessary decimal places.",
        "Verify dashboard freshness timestamp and data-source label are visible in the header."
      ]
    }
  ],
  "rules": [
    "5-Second Rule: a first-time viewer must identify the overall health (good/bad) and biggest driver within 5 seconds.",
    "Number Formatting: use K/M/B suffixes on cards and charts (e.g., $1.42M instead of $1,423,891.22); keep exact decimals for detail tables.",
    "Color Discipline: max 2-3 semantic colors plus neutral grays; verify red/green pairs work for colorblind viewers (use icons/arrows +/- alongside color)."
  ],
  "pitfalls": [
    "Displaying 15+ unprioritized charts on one scrolling page with no clear takeaway.",
    "Showing raw counts without targets or prior-period comparisons.",
    "Using pie charts with 8+ slices instead of a sorted horizontal bar chart."
  ],
  "checklist": [
    "Wireframe / layout specification (Top KPI row, Middle driver charts, Bottom exception table).",
    "Metric-to-chart mapping table with exact comparison baselines (WoW, YoY, vs Plan).",
    "Filter specification and default state definitions.",
    "Visual clarity & accessibility audit checklist (color, formatting, freshness timestamp)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
