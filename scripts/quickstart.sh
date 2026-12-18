#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="323"
SKILL_SLUG="seo-podcast-webinar-repurposing"
REPO_URL="https://github.com/vbc-official/seo-podcast-webinar-repurposing.git"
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
  printf '  - %s: %s\n' "Source Recording & Transcript" "Full transcript (with speaker labels and timestamps) plus video/audio link of the webinar or podcast."
  printf '  - %s: %s\n' "Guest / Speaker Details" "Speaker names, titles, handles, and approved takeaways or sensitive topics to omit."
  printf '  - %s: %s\n' "Target Channels" "Active channels across SEO blog, newsletter, LinkedIn, X, and vertical short-form video."
  printf '  - %s: %s\n' "Primary Conversion Offer" "On-demand replay page, template download, or product CTA to link where appropriate."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Timestamped Transcript Highlight Map identifying the 5 core insights and 4 video clip ranges."
  printf '%s\n' "2. [ ] Complete copy for all 15 multi-channel assets (SEO article outline/draft, newsletter, 4 clip hooks, 7 social posts, quote cards)."
  printf '%s\n' "3. [ ] 3-week staggered distribution calendar with speaker-tagging notes."
  printf '%s\n' "4. [ ] Quote-accuracy and link-tracking verification check."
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
