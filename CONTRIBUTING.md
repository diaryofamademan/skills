# Contributing

Thank you for helping improve these open agent skills. This document describes how skills in this repository are structured and what we expect in pull requests.

## Skill folder conventions

Each skill lives in its **own top-level folder** (for example `fundraising/`). A complete skill includes:

| File / folder | Purpose |
| --- | --- |
| `SKILL.md` | **Required.** Agent instructions with YAML frontmatter at the top. |
| `README.md` | **Required.** Human-facing overview, usage, and folder map. |
| `CHANGELOG.md` | **Required.** Version history; add an entry when you bump the skill version. |
| `references/` | **Required** when the skill needs depth material (checklists, glossaries, paraphrased sources). Include a `references/README.md` index when there are multiple files. |

### `SKILL.md` frontmatter

Use YAML frontmatter with at least:

```yaml
---
name: short-kebab-name
description: "One line: when to use this skill and what it covers."
version: x.y.z
author: Open skills contributors
license: MIT
---
```

- **`name`** must match the folder name when possible.
- **`description`** should be a single clear sentence agents can match against user intent.
- Bump **`version`** (semver) for meaningful skill changes and document the change in `CHANGELOG.md`.

## Content rules

### No personal or company-specific data

Do **not** commit:

- Private cap tables, investor lists, or pipeline spreadsheets from real deals
- Internal email threads, term sheets, or contracts from live negotiations
- Credentials, API keys, or customer PII

Skills should read as **general playbooks** anyone can run with their own data.

### Credit your sources

- Paraphrase public sources; link to the **official URL** in the reference file or `SKILL.md` sources table.
- Do **not** paste full copyrighted documents (NVCA/ILPA/YC forms, book chapters, paywalled PDFs) into the repo.
- When you add or refresh a reference, note what you used (blog summary, official form page, etc.) so maintainers can verify later.

### Diagrams and icons required

A skill's main entry point should explain its workflow visually. Reference docs need a diagram only where it clarifies a process. For diagrams and icons that you add or change:

- At least one **GitHub-renderable `mermaid` diagram** near the top that explains that file’s content.
- **Icons** only from the **Hugeicons FREE** set (MIT, Stroke Rounded — never Pro), committed as SVGs under the skill’s `assets/icons/`, with the Hugeicons license (`assets/icons/LICENSE.md`) and the skill’s icon mapping table (`assets/icons/README.md`).

Keep diagrams and icons in sync in the same PR when the workflow they describe changes. Before opening the PR, run the skill’s `scripts/verify-assets.sh` (or validate mermaid with `@mermaid-js/mermaid-cli`) so image paths resolve, icons match upstream Hugeicons, and mermaid blocks render. This rule applies to every contributor, human or agent.

### Grep-clean hygiene

Before submitting a PR, run the **repository hygiene scan** your reviewer will use: a case-insensitive search from the repo root for legacy internal codenames, old private-repo path tokens, and company-specific product strings that must not appear in public skills. The scan should return **zero matches** anywhere in the tree.

The maintainer’s personal name may appear only in the root `README.md`, `LICENSE`, and this file—not inside skill folders. Each skill folder should likewise stay free of maintainer-identifying strings used for privacy checks (see that skill’s verification notes if present).

### Human checkpoints

Skills that touch fundraising, contracts, or external communication must keep **explicit guardrails**: agents draft; humans approve binding steps. Do not remove or weaken checkpoint language without a clear reason in the PR description.

## Pull request process

1. Fork or branch from `main` using the project’s branch naming conventions.
2. Make focused changes (one skill or one concern per PR when possible).
3. Update `CHANGELOG.md` and `version` in `SKILL.md` when the agent-facing behavior or references change materially.
4. Describe **what you changed**, **why**, and **sources** for new reference material.
5. Open a PR against `main`. Maintainers will review for structure, credits, and hygiene.

## Publishing checklist

When a change is published to this repo — a new skill, a version bump, or a rename — two follow-ups ride in the same pass, so the repo does not drift against itself:

1. **Synchronize the roster and release metadata.** Give each skill a role and stage in `playbook/references/roster.md`. Match the root README and any existing marketplace entry to the skill frontmatter; adding a marketplace listing is a separate release decision. Run `python3 scripts/check-playbook.py` and `python3 -m unittest discover -s tests`. **Update the root README skills table.** Every row's version matches the `version` in that skill's `SKILL.md`, and a new or renamed skill gets its row under its current name.
2. **Sweep for stale skill names.** Search the whole repo for the old names of renamed skills (for example `comms`, `80-20`, `10x-agents`) and for any skill name that does not exist in this repo. A skill's own history keeps the name it carried at the time — CHANGELOG entries are not rewritten. Live text uses current names only: procedures, rosters, references, and scripts.

## Questions

Open a [GitHub Issue](https://github.com/diaryofamademan/skills/issues) for questions, source suggestions, or larger proposals before a big rewrite.
