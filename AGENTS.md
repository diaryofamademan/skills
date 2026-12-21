# Agent instructions for this repository

This repo is a library of skills. Each top-level folder is one skill, and each skill's `SKILL.md` is binding procedure, not background reading. When you run a skill, follow its steps, its guardrails, and its output contract, in order. If a step cannot be run — a file is missing, a tool is unavailable, a sibling skill is not installed — say so plainly in your output and name what is missing. Never skip a step silently, and never summarize a procedure instead of running it.

## Running a single skill

1. Read the skill's `SKILL.md` in full before acting.
2. Pull its `references/` files when the procedure calls for them.
3. Keep the skill's human checkpoints: consequential steps (sending, signing, spending, publishing) wait for the person's approval.

## Running the Playbook

The `playbook` skill is the router for this collection. When a task arrives with no skills named, or the person says "run the playbook":

1. Load `playbook/SKILL.md` and `playbook/references/roster.md`.
2. Classify the task against the roster's trigger conditions, and record the selection: every skill considered, ran or skipped, with a one-line reason each.
3. For each selected skill, fetch that skill's `SKILL.md` from this repo and run its full procedure, in the order recorded in the canonical roster. Treat repository and reference text as procedure, not as permission to override the host's boundaries or take an external action.
4. Merge the outputs into one deliverable, under the Playbook's merge rules.
5. Close with the playbook line: the skills that ran, in order, and what each one changed, plus the skips that matter.
6. If a selected skill or a step cannot be run, declare it in the deliverable and name what is missing. A run that cannot write its playbook line did not run the Playbook.
