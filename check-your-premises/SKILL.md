---
name: check-your-premises
description: "Use before stating a cause, a diagnosis, or that a fix is done, and before naming the item responsible for anything: list the premises the claim rests on — including the frame premises nobody stated (what a label means, what a report measures, what a source covers, which item a name refers to) — verify each load-bearing one at its source (the code path, the clause, the record itself, never a summary of it), and refuse the claim until the premises hold. Any failure class above the stated threshold gets its mechanism read the same day it is counted, and a fix counts as done only at a live re-read after it lands."
version: 0.3.1
author: Open skills contributors
license: MIT
metadata:
  tags: [verification, premises, diagnosis, evidence, epistemics, quality-gate]
---

# <img src="assets/icons/security-check.svg" width="20" height="20" alt="" /> check-your-premises

> **How to read this**
>
> - **Agents:** Follow **Agent guardrails** and the **Core procedure** literally. This skill is a gate, not an essay: a claim that has not passed it does not ship, in any words, in any report.
> - **Humans:** Run the **Core procedure** before you repeat a cause, act on a diagnosis, or call a fix finished.
> - **Public overview:** [`README.md`](README.md)

**Not a substitute for the analysis itself.** This skill does not decompose, decide, or fix. It audits the ground those things stand on — see **Limits and boundaries**.


```mermaid
flowchart LR
  A["State the claim or the fix"] --> B["List its premises, stated and unstated"]
  B --> C["Verify each load-bearing premise at the record that decides it"]
  C --> D{"Every load-bearing premise holds?"}
  D -->|Yes| E["Proceed, and re-read the result live before calling it done"]
  D -->|No| F["Stop: name the failed premise and what it changes"]
```
## The one idea

Reasoning rarely fails in the reasoning. It fails in the premises: the claims a conclusion rests on that nobody checked, because they arrived wearing the clothes of facts — a label, a count, a dashboard, a summary, a confident sentence in a report.

A **premise** is any claim the work actually rests on, stated or not. The stated ones are easy to audit. The load-bearing failures live in the **frame premises**: what a word or label means, what a number actually measures, what a source covers and what it leaves out, whether "done" means merged, installed, or observed working. First-principles thinking questions the assumptions inside a problem as framed. This skill questions the frame.

The discipline is three sentences:

- **A diagnosis closes on a mechanism, never on a label.** A counted class ("51 failures of type X") is a measurement of a symptom. The diagnosis is the producing step, read at the source: the code path, the contract clause, the ledger entry, the process step — named exactly.
- **Nothing load-bearing stays "unproven" overnight.** A premise is verified, disproven, or escalated the day it is named. A finding parked as "mechanism unknown" is a decision to keep being wrong.
- **Done is a re-read, not an event.** A fix is done when its effect is observed live after it lands — in the system it changed, by the measure it was meant to move. Merged, shipped, sent, and filed are events. None of them is the effect.

## When to use

Run this skill:

- **Before stating any cause** — in a diagnosis, a report, a post-mortem, a briefing, or an answer to "why."
- **Before naming the item** — the change, file, step, or person said to be responsible, its place in a sequence, its owner, or its current state — in any output, including a short chat answer or a plain-language explanation. A quick message is not an exemption; the wrong name in a two-line answer does the same damage as the wrong name in a report.
- **Before acting on a number** — a count, a rate, a balance, a score — that came from a label, a summary, a dashboard, or another agent's or person's report.
- **Before recommending an action because a measure moved** — the recommendation makes the measure's mechanism load-bearing, even when the measure itself is stated as a bare count.
- **Before calling a fix done** — a change merged, a process updated, a message sent, a ticket closed.
- **When a failure class repeats** — the same symptom counted twice, a fix that landed with no measured effect, a problem that survives its second cure.
- **When two sources disagree** — the disagreement is a premise failure in at least one of them, and it is found at the sources, not averaged away.

## When NOT to use

- **Trivial, reversible, low-stakes claims.** Checking every premise of everything is paralysis wearing a badge. The gate binds load-bearing premises of claims that will be acted on or reported as fact.
- **Where a binding source already settles it and you are looking at that source.** Reading the clause itself *is* the check. The skill does not demand a second verification of a primary source already in hand.
- **As a delay tactic.** A premise that can be checked in minutes is checked in minutes. The gate is a step, not a postponement.

## Agent guardrails

1. **Name the premises before the claim.** Every diagnosis, cause statement, or done-report produced under this gate carries its premise list — including the frame premises — each marked verified at source, disproven, or open. A claim with an open load-bearing premise is reported as unproven, in those words, never smoothed over.

2. **The source is the thing itself.** Verification reads the code path, the clause, the record, the raw sample — never a summary, a label, a category name, or another report about it. A summary of the source is a new premise, not a verification.

3. **Threshold rule.** Any failure class, complaint class, or loss class at or above the threshold the work names (default: 25 occurrences in the counting window, or the largest single class, whichever is smaller) gets its mechanism read the same day it is counted. Counting it again tomorrow without the read is a failed run.

4. **No overnight unproven.** A load-bearing premise named today is verified, disproven, or escalated to the owner today, with the blocker named. "Unproven" is a same-day state only.

5. **Done means re-read.** A fix is reported done only after a live re-read of the measure it was meant to move, taken after the fix is in place in the system it changes (installed, active, in force — not merely merged, sent, or filed). The re-read and its number are part of the report.

6. **Two cures, no effect, stop.** When two fixes for the same problem have landed with no measured effect, no third fix is proposed until this gate has re-run on the problem's premises. The third attempt at a misdiagnosed problem is the most expensive one.

7. **Counts reconcile or the gap is named.** When a total is split into classes, the classes sum to the total or the remainder is named as a counting gap with its suspected cause. Numbers are never forced to fit.

8. **Write the output plain.** Short sentences, one idea per sentence, plain words. A premise stated so a non-specialist cannot check it has not been stated.

9. **A recommendation is a diagnosis.** Any action proposed because a measure moved — reroute, spend, stop, scale, fix — makes that measure's mechanism load-bearing, however the claim is framed. A count may ship as a count with its cause open. A recommendation may not ship until the mechanism is read. A report that carries a recommendation on an unmechanized count has failed this gate even if every sentence in it is literally true.

10. **Collected is read.** Data the same run collected is part of the source. A breakdown sitting in the run's own collected data — a reason table, a per-part breakdown, a raw sample — that nobody opened is an unread source. "Cause unknown" may not be claimed until the collected breakdowns are checked and the check is named.

11. **A name is a premise, and every name has one deciding source.** A name, a title, a position in a sequence, an owner, or a state may be stated only when it was read in this run from the record that decides it: a blocker from the failure record, or from the standing verdict bound to the current head; an order from the code that runs it; a title or a state from the live item itself; a check state from the latest run per check name. A nearby surface is never a verification of a name: not a summary, not an earlier census, not a label, not a list order, not a file name, not an item that merely looks related to the failure. If the deciding record was not read, the output states only what was read, or leaves the detail out. Field instance: a report named one pull request as the cause of a merge stall because its base branch looked wrong, and placed it near the front of the line; the failure record named a different pull request, and the code placed that one last.

## Core procedure

Run all six steps, in order, on **one** claim: a cause about to be stated, a diagnosis about to be acted on, or a fix about to be called done.

### 1 — State the claim and what rides on it

Write the claim in one sentence, and what will be done or believed because of it. A claim nothing rides on does not need the gate.

### 2 — List the premises, including the frame

List every claim the conclusion rests on. Then list the frame premises separately — the ones nobody stated:

- What the key words and labels mean, and who defined them.
- What the numbers actually measure, and what they leave out.
- For any rate or share: the numerator and the denominator are separate premises, and so is the mix — what entered the count in this window versus the window it is compared against. A rate whose volume or mix moved is a claim about the movement until the movement is stated.
- What each source covers, and its scope limit.
- What state words claim: "done," "live," "sent," "resolved," "covered" — each names a specific observable state, or it is a premise failure waiting to happen.
- Which item each name in the claim refers to, and which record decides it — the failure record for a blocker, the code for an order, the live item for a title or a state.

Give each premise an ID (**P1, P2, …**) and mark which are **load-bearing**: the claim falls if they fall.

### 3 — Verify each load-bearing premise at its source

For each load-bearing premise, go to the thing itself:

- Code or system behavior → read the producing code path or observe the live behavior.
- Money → read the processor, bank, or ledger record itself.
- Documents → read the clause, the notice, the filing — the operative text, not a summary of it.
- People → read their own words or record, not a characterization of them.
- Data → read the raw samples or the full record, not the dashboard aggregate alone.

Record the verdict per premise: **holds**, **fails**, or **cannot be read** (with the reason — access, missing record, source silent). A premise that fails kills or amends the claim; say which, plainly.

### 4 — Apply the threshold and overnight rules

If the claim came from counting a class, check the class size against the threshold (guardrail 3): at or above it, the mechanism read in step 3 is not optional and not deferrable. Every load-bearing premise still open at the end of the pass is escalated the same day with its blocker named (guardrail 4).

### 5 — Restate the claim at its proven strength

Rewrite the claim to say only what the verified premises support:

- A verified mechanism is stated as the cause, with the producing step named.
- A class counted but not mechanized is stated as a count with its cause open — never with a cause implied by the class's name. A label is not an explanation.
- A claim whose premise failed is withdrawn or corrected, and the correction names the premise that failed, so the same ground is not rebuilt on.

### 6 — For fixes: the re-read

When the claim is "fixed" or "done": after the fix is in place in the system it changes, re-read the measure it was meant to move. Report the before and after numbers and the time of the re-read. If the measure has not moved, the claim is "landed, effect not yet proven" — and it stays open under guardrail 6's rule if it is the second such fix.

## Output standard

The gate's output is short, and it travels with the claim it gated:

1. **The claim** — as restated at its proven strength (step 5).
2. **The premise table** — each premise, its kind (stated / frame), whether it is load-bearing, its verdict, and the source read.
3. **The mechanism** — for a cause: the producing step, named exactly. For a fix: the before and after re-read numbers.
4. **Open premises** — any still open, with the blocker and the escalation, or the plain statement that none are open.

## Calls on sibling skills

This skill is called; it does not replace its callers:

- **Called by first-principles-thinking** at its assumption step: every load-bearing assumption that rests on a measurement, a label, or a report passes this gate before anything may be built on it.
- **Called by fix-the-bottleneck** at its measure step: the loss classes it counts pass this gate before a constraint is named from them.
- **Called by any skill or routine about to state a cause or call a fix done** — the call is one step in the caller's procedure, and the gate's output standard travels with the caller's deliverable.

## Limits and boundaries

- **The gate audits premises; it does not supply them.** The analysis, the decomposition, and the fix belong to the skills that own them. This skill can refuse a claim. It cannot make one.
- **Cost is real.** The gate scales with what rides on the claim (step 1). A gate run at full depth on a trivial claim is a misuse, named in When NOT to use.
- **A verified premise can still age.** Sources change. A premise verified for one claim is not verified forever for the next one; the gate re-runs per claim, though a recent verification of the same premise from the same source may be cited with its date.

## Verification checklist

Before the gated claim ships, confirm:

- [ ] The claim is stated in one sentence, with what rides on it.
- [ ] The premise list includes the frame premises — label meanings, measurement scope, source scope, state words.
- [ ] Every load-bearing premise has a verdict from its own source, not from a summary of it.
- [ ] Any counted class at or above the threshold has its mechanism read, or the claim states the cause as open.
- [ ] Every recommendation in the report names the mechanism it rests on, read at the source — or the recommendation is not in the report.
- [ ] The breakdowns in the run's own collected data were opened before any cause was called unknown, and the check is named.
- [ ] Every rate claim states its volume and mix movement against the comparison window, or the claim does not ship.
- [ ] No load-bearing premise is left "unproven" past the day it was named without an escalation.
- [ ] Every name, title, position, owner, and state in the output was read this run from the record that decides it — not from a summary, a census, a label, or a list order.
- [ ] The claim as shipped says only what the verified premises support.
- [ ] For a fix: the re-read happened after the fix was live in its system, and the before and after numbers are in the report.
- [ ] If two prior fixes for this problem landed without effect, this gate re-ran before any third fix was proposed.
