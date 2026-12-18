# Designing Executive BI Dashboards That Drive Decisions (Thiết kế BI Dashboard điều hành hỗ trợ ra quyết định nhanh)

> **Category / Danh mục:** Data Analytics & Spreadsheets | **Repository:** `vbc-official/dat-bi-dashboard-storytelling` | **License:** MIT

- **EN:** Architects executive and operational BI dashboards with clear visual hierarchy, contextual comparisons, and action thresholds so decision-makers grasp performance in under 30 seconds.
- **VI:** **Thiết kế BI Dashboard điều hành hỗ trợ ra quyết định nhanh** - Kiến trúc bảng điều khiển BI cho lãnh đạo và vận hành với phân cấp thị giác rõ ràng, ngữ cảnh so sánh và ngưỡng hành động giúp nắm bắt hiệu suất chỉ trong dưới 30 giây.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Designing Executive BI Dashboards That Drive Decisions** (**Thiết kế BI Dashboard điều hành hỗ trợ ra quyết định nhanh**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Designing a new Looker, Tableau, Power BI, Metabase, or Superset dashboard for leadership or ops teams.
- Redesigning cluttered dashboards that have 20+ charts but fail to answer 'are we on track and what needs action?'.
- Standardizing layout, color semantics, and KPI card formatting across an analytics team.

**Sample Prompts (EN / VI):**
- *"Use `dat-bi-dashboard-storytelling` to execute Designing Executive BI Dashboards That Drive Decisions for my current project."*
- *"Áp dụng skill `dat-bi-dashboard-storytelling` (Thiết kế BI Dashboard điều hành hỗ trợ ra quyết định nhanh) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Designing Executive BI Dashboards That Drive Decisions."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Follow the Inverted Pyramid: Executive KPIs + status at top, trend & driver breakdowns in middle, granular detail tables at bottom.
- Never show a standalone number without context (vs target, vs prior period, or vs benchmark).
- Reserve bright/saturated colors exclusively for alerts and focal series; keep backgrounds, gridlines, and secondary data muted.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Audience & Cadence** | Who uses the dashboard (CEO, VP Sales, Ops Lead) and how often (daily, weekly, monthly). |
| **Core Decisions Supported** | Top 3-5 questions or actions the user must take after viewing. |
| **KPIs and Dimensions** | Approved metrics, targets/budgets, and primary filter dimensions. |
| **BI Platform Constraints** | Target tool (Power BI, Tableau, Looker, Metabase) and screen size. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Audience & Cadence": "<Who uses the dashboard (CEO, VP Sales, Ops Lead)>",
  "Core Decisions Supported": "<Top 3-5 questions or actions the user must take >",
  "KPIs and Dimensions": "<Approved metrics, targets/budgets, and primary f>",
  "BI Platform Constraints": "<Target tool (Power BI, Tableau, Looker, Metabase>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Define Audience Decisions and Scope
  - Interview or map the 3-5 concrete decisions the dashboard supports and remove any chart that does not inform one.
  - Limit each dashboard page to 1 clear theme and at most 6-9 visual components.

### Step 2: Design Top-Row KPI Summary Cards
  - Place 3-5 primary KPIs across the top with current value, % variance vs target/prior period, and a compact sparkline.
  - Use consistent directional color coding (green = favorable, red = unfavorable, accounting for metrics where lower is better like Churn or Latency).

### Step 3: Structure Middle-Row Driver & Trend Visuals
  - Pair each headline KPI with a time-series trend (showing target line) and a ranked breakdown by key segment.
  - Sort bar charts by value (descending) rather than alphabetically unless natural ordering exists.

### Step 4: Configure Interactive Filters and Detail Tables
  - Place global filters (Date Range, Region, Segment) consistently in the top bar or left rail with sensible defaults.
  - Put granular exception tables at the bottom, pre-sorted by largest variance or impact.

### Step 5: Audit Visual Clarity and Load Performance
  - Remove chart junk: redundant legends, 3D effects, rotated labels, and unnecessary decimal places.
  - Verify dashboard freshness timestamp and data-source label are visible in the header.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- 5-Second Rule: a first-time viewer must identify the overall health (good/bad) and biggest driver within 5 seconds.
- Number Formatting: use K/M/B suffixes on cards and charts (e.g., $1.42M instead of $1,423,891.22); keep exact decimals for detail tables.
- Color Discipline: max 2-3 semantic colors plus neutral grays; verify red/green pairs work for colorblind viewers (use icons/arrows +/- alongside color).

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Displaying 15+ unprioritized charts on one scrolling page with no clear takeaway.
- [!] Showing raw counts without targets or prior-period comparisons.
- [!] Using pie charts with 8+ slices instead of a sorted horizontal bar chart.

### Verification Checklist
- [ ] Wireframe / layout specification (Top KPI row, Middle driver charts, Bottom exception table).
- [ ] Metric-to-chart mapping table with exact comparison baselines (WoW, YoY, vs Plan).
- [ ] Filter specification and default state definitions.
- [ ] Visual clarity & accessibility audit checklist (color, formatting, freshness timestamp).

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/dat-bi-dashboard-storytelling.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\dat-bi-dashboard-storytelling` (Windows) or `~/.gemini/config/plugins/dat-bi-dashboard-storytelling` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/dat-bi-dashboard-storytelling/` into `.agents/skills/dat-bi-dashboard-storytelling` or `.claude/skills/dat-bi-dashboard-storytelling`.

### Repository Layout / Cấu trúc tệp
```text
dat-bi-dashboard-storytelling/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/dat-bi-dashboard-storytelling/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
