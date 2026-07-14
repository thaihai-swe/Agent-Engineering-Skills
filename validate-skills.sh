#!/usr/bin/env bash
# validate-skills.sh — Validate skill package structure and portability
# Run from repo root before any push/release

set -uo pipefail

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

PASS=0
FAIL=0
WARN=0

check() {
  local desc="$1"
  local cmd="$2"
  if eval "$cmd" >/dev/null 2>&1; then
    echo -e "${GREEN}✓${NC} $desc"
    PASS=$((PASS + 1))
  else
    echo -e "${RED}✗${NC} $desc"
    FAIL=$((FAIL + 1))
  fi
}

warn() {
  local desc="$1"
  local cmd="$2"
  if eval "$cmd" >/dev/null 2>&1; then
    echo -e "${YELLOW}⚠${NC} $desc"
    WARN=$((WARN + 1))
  else
    echo -e "${GREEN}✓${NC} $desc (clean)"
    PASS=$((PASS + 1))
  fi
}

echo "=== Agent Architect Toolkit — Skill Validation ==="
echo

# 1. Root structure
check "Root README.md exists"   "[[ -f README.md ]]"
check "Root SKILLS-GUIDE.md exists" "[[ -f SKILLS-GUIDE.md ]]"
check "LICENSE exists"           "[[ -f LICENSE ]]"
check "CONTRIBUTING.md exists"   "[[ -f CONTRIBUTING.md ]]"
check "CHANGELOG.md exists"      "[[ -f CHANGELOG.md ]]"
check "validate-skills.sh executable" "[[ -x validate-skills.sh ]]"

# 2. Skills directory exists
check "skills/ directory exists" "[[ -d skills ]]"

# 3. Each skill directory
for skill_dir in skills/*/; do
  skill=$(basename "$skill_dir")
  echo
  echo "--- Validating skill: $skill ---"

  check "$skill/SKILL.md exists"    "[[ -f ${skill_dir}SKILL.md ]]"
  check "$skill/README.md exists"   "[[ -f ${skill_dir}README.md ]]"

  # Frontmatter presence
  check "$skill frontmatter: name"  "grep -q '^name:' ${skill_dir}SKILL.md"
  check "$skill frontmatter: description" "grep -q '^description:' ${skill_dir}SKILL.md"
  # Portability checks
  warn "$skill SKILL.md contains absolute paths" \
    "grep -qE '(^|[^/])(/Users|/home|/root|C:\\\\)/' ${skill_dir}SKILL.md"
  warn "$skill SKILL.md references .codex or .agents paths" \
    "grep -qE '(\\.codex|\\.agents)/' ${skill_dir}SKILL.md"
  warn "$skill SKILL.md references .codex-plugin" \
    "grep -q '\\.codex-plugin' ${skill_dir}SKILL.md"
  warn "$skill SKILL.md references CoreZero or agent-runtime" \
    "grep -iqE '(corezero|agent-runtime)' ${skill_dir}SKILL.md"

  # README quality gate
  warn "$skill README.md missing title" \
    "! grep -q '^# ' ${skill_dir}README.md"
  warn "$skill README.md missing 'When To Use' section" \
    "! grep -qiE 'when to use' ${skill_dir}README.md"
  warn "$skill README.md missing example usage" \
    "! grep -qiE 'example|usage' ${skill_dir}README.md"

done

echo
echo "=== Summary ==="
echo -e "${GREEN}Passed: $PASS${NC}"
echo -e "${YELLOW}Warnings: $WARN${NC}"
echo -e "${RED}Failed: $FAIL${NC}"

if [[ $FAIL -gt 0 ]]; then
  echo -e "${RED}Validation FAILED${NC}"
  exit 1
else
  echo -e "${GREEN}Validation PASSED${NC}"
  exit 0
fi
