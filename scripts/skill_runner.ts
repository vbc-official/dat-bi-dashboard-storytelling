import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
