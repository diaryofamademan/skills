#!/usr/bin/env bash
# verify.sh — package checks for the fundraising skill.
#
# Checks:
#   1. Required files exist.
#   2. SKILL.md frontmatter carries name, version and license.
#   3. SKILL.md carries its sections.
#   4. No banned personal or company-specific terms anywhere in the package.
#   5. README.md section headings match this package's layout.
#   6. CHANGELOG.md carries the current version entry.
#   7. Diagrams and icons: mermaid in SKILL.md and README.md; title icons.
#
# Exit 0 = all checks pass. Exit 1 = at least one failure.

set -u
cd "$(dirname "$0")/.." || exit 1
FAIL=0

ok()   { printf 'ok   %s\n' "$1"; }
bad()  { printf 'FAIL %s\n' "$1"; FAIL=1; }

# 1. Required files
for f in SKILL.md \
         README.md \
         CHANGELOG.md \
         references/README.md \
         assets/icons/money-01.svg \
         assets/icons/LICENSE.md \
         assets/icons/README.md; do
  if [ -f "$f" ]; then ok "exists: $f"; else bad "missing: $f"; fi
done

# 2. Frontmatter
head -20 SKILL.md | grep -q '^name: fundraising$' \
  && ok "frontmatter: name" || bad "frontmatter: name missing or wrong"
head -20 SKILL.md | grep -q '^version: ' \
  && ok "frontmatter: version" || bad "frontmatter: version missing"
head -20 SKILL.md | grep -q '^license: MIT$' \
  && ok "frontmatter: license MIT" || bad "frontmatter: license missing or not MIT"
VERSION="$(grep -m1 '^version: ' SKILL.md | awk '{print $2}')"

# 3. Required SKILL.md sections
while IFS= read -r s; do
  [ -z "$s" ] && continue
  grep -qF "$s" SKILL.md \
    && ok "section: $s" || bad "section missing: $s"
done <<'SECTIONS'
End-to-end references
Sources
When to use
Agent guardrails: stop and ask the human
Authorization and boundaries
Shared core process (all tracks)
TheList — pipeline tracking
Outreach cadence (defaults)
Reporting (all tracks)
Agent procedure
Red flags (cross-track)
Track — Startup seed / venture
Track — Fund raising from LPs
Track — Selling the company / M&A
Calls on sibling skills
Output standard
Verification checklist
SECTIONS

# 4. Banned personal / company specifics (this skill is general-use;
#    no real person, company, or internal system may appear in it)
BANNED="Ian Balina|Token Metrics|tokenmetrics|TokenMetrics"
if grep -rniE "$BANNED" --exclude-dir=.git --exclude=verify.sh . >/dev/null 2>&1; then
  bad "banned personal/company-specific term found:"
  grep -rniE "$BANNED" --exclude-dir=.git --exclude=verify.sh . | sed 's/^/     /'
else
  ok "no banned personal/company-specific terms"
fi

# 5. README headings match this package's layout, in order
EXPECTED="What this is
Who it is for
Process at a glance
How to use with an agent
Folder map
Sources and credits
Contributing
License
Version
Get the skill"
ACTUAL="$(grep '^## ' README.md | sed -E 's/<[^>]*>//g; s/^## +//; s/ +$//')"
if [ "$ACTUAL" = "$EXPECTED" ]; then
  ok "README headings match the package layout"
else
  bad "README headings differ from the package layout:"
  diff <(printf '%s\n' "$EXPECTED") <(printf '%s\n' "$ACTUAL") | sed 's/^/     /'
fi

# 6. CHANGELOG carries the current version
if [ -n "$VERSION" ] && grep -q "^## $VERSION" CHANGELOG.md; then
  ok "CHANGELOG entry for $VERSION"
else
  bad "CHANGELOG entry missing for version $VERSION"
fi

# 7. Diagrams and icons
for f in SKILL.md README.md; do
  grep -q '```mermaid' "$f" \
    && ok "mermaid: $f" || bad "mermaid missing: $f"
done
head -15 SKILL.md | grep -q '<img' \
  && ok "SKILL title carries an icon" || bad "SKILL title icon missing"
head -4 README.md | grep -q '<img' \
  && ok "README title carries an icon" || bad "README title icon missing"

printf '\n'
if [ "$FAIL" -eq 0 ]; then
  printf 'VERIFY: PASS (fundraising %s)\n' "$VERSION"
else
  printf 'VERIFY: FAIL\n'
fi
exit "$FAIL"
