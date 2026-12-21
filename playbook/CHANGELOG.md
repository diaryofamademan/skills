# <img src="assets/icons/link-01.svg" width="20" height="20" alt="" /> Changelog

## 0.2.0 — 2026-12-21

- Use one ordered roster, explicit completion states, and bounded sibling calls.

## 0.1.6 — 2026-12-07

Package conformance pass, under the repo's CONTRIBUTING rule on diagrams and icons. The icon set gains the Hugeicons license file and the icon mapping table the rule requires (assets/icons/LICENSE.md, assets/icons/README.md). No procedure content changed.

## 0.1.5 — 2026-12-07

- Roster: perception-is-reality added at the Position phase (row 25 in the summary table, full entry in references/roster.md). It owns how a subject is perceived in deciding encounters; positioning keeps the market position.

## 0.1.4 — 2026-12-04

- Roster names brought current: the critical-agents entry's hand-off no longer calls its record by the skill's old name (10x-agents), and the mascot-system entry now names funnel-operator as the skill that calls it at its assets stage, instead of a channel-operator name no repo skill carries. No order or content change.
- The package check (scripts/verify.sh) carried the same stale names in its own roster list — 80-20, comms, 10x-agents — and missed several roster skills, so it failed checks it should have passed. The list now names the full current roster, and the check passes.

## 0.1.3 — 2026-11-29

- Roster rename: the Understand-phase skill published earlier today as eighty-twenty is renamed 80-20 (the concept is written with numbers). Roster table, phase prose, and references/roster.md updated to the new name; no order or content change.

## 0.1.2 — 2026-11-29

- The roster gains a Gate phase: check-your-premises is wired in as row 0, running before Understand on every run — the premises a task's claims rest on, stated and frame premises alike, are listed and the load-bearing ones verified at their sources before anything is built on them. This wiring was added to the local package earlier on 2026-11-29 without a version bump; it is recorded here, in the bump that carries it.

- The roster gains 80-20 (Understand, before fix-the-bottleneck): where a result concentrates — drivers ranked from data, the top slice recursed from the 20% to the 4% to under 1% until the surviving item is actable this week — plus the cut list and the zero-based reallocation of what the cuts free. It hands a surviving item that is a flow constraint to fix-the-bottleneck.

- The roster gains 10x-agents (Decide, after due-diligence): the few roles that carry an agent-run operation — drawn from the strategy before any agent is looked at, each critical role's agent audited with the RACER test, and the resourcing rule that a critical role gets the strongest model, a real budget, and proper tooling — with the audit's human form where a person holds a critical role.

- The roster gains the-10x-rule (Plan, first in the phase): the 10x target — the four-part anatomy of outcome, measure, deadline, and guardrails; the how-question; the model test; decomposition into drivers whose multipliers multiply to the target; the four-degrees action audit; and the never-shrink rule. It runs before one-page-marketing-plan inside the phase, because the target is set before the plan that carries it is built.

- Roster table renumbered to 25 rows (0–24); full entries for the three new skills added to references/roster.md in the same positions.

## 0.1.1 — 2026-11-26

- The roster gains zero-to-one (Position phase, after positioning): the creation-or-copying verdict on Thiel's frame, with the secret, the definite plan, the monopoly read, and the beachhead sequence. The Position phase order now runs positioning, zero-to-one, business-model-canvas, vision-and-manifesto — the creation verdict precedes the model record. Roster table renumbered; zero-to-one's full entry added to references/roster.md.

## 0.1.0 — 2026-11-23

First release. The skill is the router for the Made Man Playbooks: given a substantive task, it names the task in one sentence, classifies it against the roster's trigger conditions, selects the skills that match — recording every consideration, ran or skipped, with its reason — runs the selected skills in the collection's fixed order (understand, decide, position, plan, say), merges their outputs into one deliverable under the skills' own boundary rules, runs the writing pass, and closes with the playbook line naming which skills ran and what each one changed.

The release carries the full roster of sixteen playbook skills with their triggers, inputs, and hand-offs; the guardrails that keep the router honest — it stands down on trivial tasks, never runs a skill as decoration, never overrides a selected skill's own gates, and never invents a skill that is not in the roster; and a worked example generalized from a real run, in which six skills decided which of two video channels a founder should build first, and the run's largest finding was a skill the roster did not have yet.

Built in publish shape from the first draft: output contract, worked example, limits and boundaries, icons, and a verify script that checks, among the package's own files, that every skill named in the roster exists on disk.
