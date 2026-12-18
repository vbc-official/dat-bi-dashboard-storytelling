---
name: dat-bi-dashboard-storytelling
description: >-
  Use when: Designing a new Looker, Tableau, Power BI, Metabase, or Superset dashboard for leadership or ops teams. Architects executive and operational BI dashboards with clear visual hierarchy, contextual comparisons, and action thresholds so decision-makers grasp performance in under 30 seconds. Produces: Wireframe / layout specification (Top KPI row, Middle driver charts, Bottom exception table). | Kích hoạt khi cần: Thiết kế BI Dashboard điều hành hỗ trợ ra quyết định nhanh - Kiến trúc bảng điều khiển BI cho lãnh đạo và vận hành với phân cấp thị giác rõ ràng, ngữ cảnh so sánh và ngưỡng hành động giúp nắm bắt hiệu suất chỉ trong dưới 30 giây..
---

# Designing Executive BI Dashboards That Drive Decisions (Thiết kế BI Dashboard điều hành hỗ trợ ra quyết định nhanh)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Data Analytics & Spreadsheets | **Repository:** `vbc-official/dat-bi-dashboard-storytelling`
> **VI Summary:** Kiến trúc bảng điều khiển BI cho lãnh đạo và vận hành với phân cấp thị giác rõ ràng, ngữ cảnh so sánh và ngưỡng hành động giúp nắm bắt hiệu suất chỉ trong dưới 30 giây.

## 1. When to Use / Khi nào kích hoạt
- Designing a new Looker, Tableau, Power BI, Metabase, or Superset dashboard for leadership or ops teams.
- Redesigning cluttered dashboards that have 20+ charts but fail to answer 'are we on track and what needs action?'.
- Standardizing layout, color semantics, and KPI card formatting across an analytics team.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Follow the Inverted Pyramid: Executive KPIs + status at top, trend & driver breakdowns in middle, granular detail tables at bottom.
- Never show a standalone number without context (vs target, vs prior period, or vs benchmark).
- Reserve bright/saturated colors exclusively for alerts and focal series; keep backgrounds, gridlines, and secondary data muted.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Audience & Cadence** | Who uses the dashboard (CEO, VP Sales, Ops Lead) and how often (daily, weekly, monthly). |
| **Core Decisions Supported** | Top 3-5 questions or actions the user must take after viewing. |
| **KPIs and Dimensions** | Approved metrics, targets/budgets, and primary filter dimensions. |
| **BI Platform Constraints** | Target tool (Power BI, Tableau, Looker, Metabase) and screen size. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- 5-Second Rule: a first-time viewer must identify the overall health (good/bad) and biggest driver within 5 seconds.
- Number Formatting: use K/M/B suffixes on cards and charts (e.g., $1.42M instead of $1,423,891.22); keep exact decimals for detail tables.
- Color Discipline: max 2-3 semantic colors plus neutral grays; verify red/green pairs work for colorblind viewers (use icons/arrows +/- alongside color).

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Displaying 15+ unprioritized charts on one scrolling page with no clear takeaway.
- [!] Showing raw counts without targets or prior-period comparisons.
- [!] Using pie charts with 8+ slices instead of a sorted horizontal bar chart.

### Verification Checklist
- [ ] Wireframe / layout specification (Top KPI row, Middle driver charts, Bottom exception table).
- [ ] Metric-to-chart mapping table with exact comparison baselines (WoW, YoY, vs Plan).
- [ ] Filter specification and default state definitions.
- [ ] Visual clarity & accessibility audit checklist (color, formatting, freshness timestamp).
