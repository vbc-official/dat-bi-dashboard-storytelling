#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="208"
SKILL_SLUG="dat-bi-dashboard-storytelling"
REPO_URL="https://github.com/vbc-official/dat-bi-dashboard-storytelling.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Target Audience & Cadence" "Who uses the dashboard (CEO, VP Sales, Ops Lead) and how often (daily, weekly, monthly)."
  printf '  - %s: %s\n' "Core Decisions Supported" "Top 3-5 questions or actions the user must take after viewing."
  printf '  - %s: %s\n' "KPIs and Dimensions" "Approved metrics, targets/budgets, and primary filter dimensions."
  printf '  - %s: %s\n' "BI Platform Constraints" "Target tool (Power BI, Tableau, Looker, Metabase) and screen size."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Wireframe / layout specification (Top KPI row, Middle driver charts, Bottom exception table)."
  printf '%s\n' "2. [ ] Metric-to-chart mapping table with exact comparison baselines (WoW, YoY, vs Plan)."
  printf '%s\n' "3. [ ] Filter specification and default state definitions."
  printf '%s\n' "4. [ ] Visual clarity & accessibility audit checklist (color, formatting, freshness timestamp)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
