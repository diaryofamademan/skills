---
name: critical-agents
description: "Use when a founder, operator, or team runs work through AI agents and needs to find the few roles that carry the operation's value and check what is running in them: the run draws the critical roles from the strategy before looking at any agent, marks the small share of roles that create most of the value, audits each role's agent with the RACER test — rebuild, autonomous, clarity, results — records a verdict per role, and applies the resourcing rule: a critical role gets the strongest model, a real budget, and proper tooling, because a critical agent role running on the cheapest setup is the expensive option. Where a critical role is held by a person, the same audit applies in its original human form."
version: 0.2.0
author: Open skills contributors
license: MIT
metadata:
  tags: [critical-agents, agents, roles, strategy, racer, resourcing, models]
---

# <img src="assets/icons/workflow.svg" width="20" height="20" alt="" /> Critical Agents

> **How to read this**
>
> - **Agents:** Follow **Agent guardrails** and the **Core procedure** literally. The roles are drawn before any agent is named, and the drawing is recorded. Every critical role is audited and carries a verdict. A run is not finished until the resourcing read and the selection standard are recorded for the roles that need them.
>
> - **Humans:** Read **The one idea**, then the output contract. If an agent setup you are shown starts from the agents already built, it has the order backwards — send it back.
>
> - **Index:** [`references/README.md`](references/README.md) · **Public overview:** [`README.md`](README.md)

**Not a substitute for the underlying work.** This skill finds the roles a strategy depends on and audits what runs in them. It does not sequence a flow or remove a process constraint (the fix-the-bottleneck skill's ground), verify a person through their references (the reference-checks skill's ground), or set the growth target the roles are drawn for (the the-10x-rule skill's ground). See **Limits and boundaries**.

```mermaid
flowchart LR
  A["0. Draw the roles<br/>from the strategy"] --> B["1. Mark the critical roles<br/>the few that carry the value"]
  B --> C["2. The RACER audit<br/>rebuild, autonomous, clarity, results"]
  C --> D["3. The verdict<br/>per role, stated plainly"]
  D --> E["4. The resourcing rule<br/>the strongest setup at the critical role"]
  E --> F["5. The selection standard<br/>proven at the target scale"]
  F --> G["6. Human-held roles<br/>and the close"]
```

## Sources

Full credit table: [`references/the-evidence.md`](references/the-evidence.md). The frame is Eric Partaker's, from his McKinsey and CEO-coaching work, set out in two published talks (2026) — practitioner work, labeled as such, and built by him for companies run by people. This skill runs the frame the other way round: agent-held roles lead, and the human case is the translation in Step 6. The concentration and productivity figures Partaker uses are McKinsey findings about human performers, as he cites them: roughly 5% of roles creating roughly 95% of a company's value, and top performers running about four times average productivity, up to eight times in the most complex roles. Carried over to agents, those figures are a frame — concentration, and the gap between a role's output and its resourcing — not a measurement of any agent. The skill grades them exactly that way, and the limits section keeps the grading plain. The RACER test is Partaker's own audit instrument, reworded here for agents: his first question asks about a person; here it asks whether you would rebuild the agent.

## When to use

- **Before a growth push.** A strategy is about to ask more of the operation than the operation has ever produced. The run checks whether the roles the strategy depends on are run at the level the strategy assumes.

- **At a build or budget moment.** New agents being added, models being chosen, a budget review, a round of cuts. The run says which roles must be protected and upgraded, and which spend is spread where it buys little.

- **When the strategy keeps shrinking.** Plans come back smaller than they went in, quarter after quarter, with no single decision explaining it. That is the signature of a strategy fitted around the agents already built — Step 0 exists to catch it.

- **When one role is quietly the constraint.** Everything waits on one role, one agent's judgment, one pipeline stage. The audit names whether the role or what runs in it is the limit, and hands the finding to fix-the-bottleneck.

## When NOT to use

- **To grade every agent.** The audit's severity is reserved for the critical roles. Running RACER across a whole fleet spends the instrument where concentration says it buys little, and turns a strategy tool into a general review.

- **As a shutdown machine.** The run produces verdicts and evidence about roles. What happens to an agent setup is the owner's decision, made with everything the owner knows and this record does not. See **Limits and boundaries**.

- **To set budgets from a price list.** The resourcing rule says what a critical role's output justifies. What a model or a tool actually costs is the user's own pricing data; this skill supplies the rule, not the numbers.

- **On an agent not yet run.** An agent with no record in the role cannot be RACER-audited. Candidates are tested by the selection standard in Step 5 and by trial runs, not by an audit of work they have not done.

## Agent guardrails

1. **Roles before agents, always.** The roles are drawn from the strategy with no agent named, and the drawing is recorded before any current setup is discussed. A run that starts from the fleet already built has failed its first step, however good the rest is.

2. **Every critical role is audited — no exemptions.** The first agent built, the owner's favorite, the expensive one, the one a partner shipped — none is exempt from RACER. The audit grades the fit between the role and what runs in it, which is a fact about the pairing, not a verdict on the builder.

3. **Hesitation is a finding, not a rounding.** If the honest answer to a RACER letter is a pause, the letter is recorded as failed, with the reason for the pause as its evidence. Averaging a hesitation away is how a known constraint stays unnamed for another year.

4. **The verdict is per role and stated plainly.** Fits, fits with tuning, does not fit, or empty — with the evidence beside it. Language that softens a verdict past recognition ("could be optimized further") is a contract violation; the tuning verdict names what tuning — instructions, tools, or model — and by when it must show.

5. **Resourcing follows the role, not the price tag.** A critical role is resourced for the output it can return: the strongest model, a real budget, proper tooling. The cheapest setup defended for a critical role is recorded as the expensive option it is, with the arithmetic shown.

6. **The avoided decision is named.** Where a mismatch is widely known and nowhere said — the agent everyone routes around, the model nobody will pay to upgrade — the record says that: the decision being avoided is itself a finding, and it is usually the real constraint.

7. **One record, shown whole.** The record shown to partners, a board, or the team is the operating record: verdicts, hesitations, and avoided decisions visible. A cleaned variant for an audience is a claims violation, the same rule this family of skills applies to canvases and positions.

8. **The skill audits; the owner decides.** No verdict in a record is an instruction to rebuild, replace, re-resource, or retire anything. The record ends at verdicts and evidence. Build decisions stay with the owner, and the record says so.

## The one idea

An operation's value is not spread evenly across its roles. A small share of roles — Partaker cites McKinsey's finding of roughly 5% of roles creating roughly 95% of a company's value, a claim about human organizations that this skill carries over to agent-run ones as a frame — carry the outcomes the whole strategy depends on: the role that reviews and ships the work every customer sees, the role whose decisions repeat across every run, the role that talks to clients. The rest of the roles matter, but they do not multiply. In an agent-run operation the concentration is sharper, not softer: an agent's output repeats identically across every run, so a weak setup in a critical role does not produce one bad week — it caps every run, at machine speed, until someone changes it. So the question is never "do we have good agents?" It is "are the few roles that multiply run at the level they multiply at?" A cheap model in a critical role does not produce a slightly smaller result; it caps the role's outcome at its level, and the strategy built on that role quietly caps with it. That capping is usually invisible because of the order most owners work in: they build the agents they can build, then fit the strategy around the fleet they have, and the strategy shrinks to fit — a little each quarter, never by a decision anyone remembers making. This skill reverses the order. Draw the roles from the strategy first, with no agent named. Mark the critical few. Then, and only then, look at what runs in them, and audit the fit with four questions sharp enough that hesitation itself is the answer. Then resource what the role's arithmetic justifies, and select to the standard the target size demands.

## The evidence in brief

Every load-bearing claim is labeled here; the full table, with grades and limits, is in [`references/the-evidence.md`](references/the-evidence.md).

- **The frame is a practitioner's, and is labeled so.** Partaker's standing is a record — McKinsey adviser, part of the early Skype team, a coach to more than a thousand CEOs by his account — not a method section. His two talks present the roles idea, the RACER test, and one worked case, all for human companies. The skill uses his procedure and his instrument, reworded for agents; it does not present his coaching results as controlled evidence that the procedure works, for people or for agents.

- **The concentration and productivity figures are McKinsey findings about people, cited by Partaker, and graded as a frame when carried to agents.** Roughly 5% of roles creating roughly 95% of value; top performers about four times as productive as average, up to eight times — eight or nine, in one telling — in the most complex roles. As claims about human performers they are practitioner-cited research claims, plausible and widely repeated, not verified primary citations in this package. As claims about agents they are not measurements at all: no study in this package measured an agent fleet's output distribution. A run uses them the way the limits section directs: as the reason the resourcing arithmetic is worth doing, never as a promise about a specific agent.

- **The UPS case is public record.** UPS's route design avoiding left turns, and the compounding saving across tens of thousands of vehicles, is documented well beyond Partaker's telling. The skill uses it for one narrow point: the 10x role at UPS was not the drivers but the route planners — a role nobody would have picked by title. Agent operations have the same trap: the role that generates is easy to see; the role that reviews, routes, or decides is where output compounds.

- **The criticism is named, and carried in the open.** A top performer's output is partly the system around them — the research on star analysts who moved firms and fell to earth is the standing warning — and the agent version is stronger, not weaker: an agent's performance is visibly made of its model, its instructions, its tools, and the pipeline around it. Concentration read carelessly also becomes an excuse to starve the unglamorous roles an operation depends on. The limits section states these at full strength, and the procedure answers structurally: the audit grades the pairing of role and setup, and a role failing inside a broken pipeline is recorded as a system finding, not an agent finding.

## Core procedure

### Step 0 — Draw the roles from the strategy

Name the few outcomes the strategy depends on — the results without which the strategy is a wish. For each outcome, draw the role that owns it: the role whose holder decides, builds, reviews, or delivers that outcome. The drawing is done with no agent named and no current fleet in view; what already exists is not yet a fact in the room. **Sibling call — the-10x-rule:** when the roles are being drawn for a 10x target, the target's outcome, measure, deadline, and guardrails define the outcomes the roles must own, and the roles are drawn at the target's size, not the current one. A role drawn at today's volume for tomorrow's target is the backwards order wearing a forward costume.

### Step 1 — Mark the critical roles

From the drawn roles, mark the critical few: the roles whose performance multiplies or caps the whole. The test is compounding — does this role's output repeat across customers, runs, markets, or years, so that a better setup changes the total and not just the task? The review-and-ship role passes it; the routing role passes it where routing decides what everything else works on; most roles honestly fail it, and that is the point — critical is a small set by construction. In a five-agent operation it may be one or two roles, usually the one that faces the customer or the one that checks the work. In a large fleet it may be the roles the other agents escalate to. In a one-agent business, the first critical role is the next agent to be built, and it is drawn now, before the building starts. Every role not marked critical is out of this run's scope: it is run and resourced normally, and the record does not grade it.

### Step 2 — The RACER audit

For each critical role, name what runs in it — the agent, its model, and its setup — or record the role as empty, and run the four questions against the agent's actual record in the role. **R — Rebuild:** if this agent vanished tomorrow, would you rebuild it first, exactly as it is? **A — Autonomous:** does it solve problems on its own, inside the authority it was given, or does everything escalate to the owner? **C — Clarity:** does it surface things the owner was not aware of, things the owner could not have seen on their own? **R — Results:** does it deliver the role's outcomes without being chased, re-prompted, and repaired into each result? Each letter is answered from evidence — runs logged, decisions taken, escalations made or not made, results delivered — not from demos or general impression. Hesitation on any one letter fails that letter, and a failed letter means the role is a found constraint, recorded as such in Step 3. The test worked slowly, with its failure shapes, is in [`references/the-racer-test.md`](references/the-racer-test.md).

### Step 3 — The verdict, per role

Each critical role gets one verdict: **fits** — the agent passes RACER and the role is served at the level the strategy assumes; **fits with tuning** — the gap is specific, named, and closable, with the tuning stated (instructions rewritten, tools added, model changed) and its deadline set; **does not fit** — the setup cannot carry the role at the size the strategy needs, however well it carried it at a smaller size; **empty** — the role is drawn and unheld, which is a verdict about the operation, not a gap in the paperwork. Where a verdict has been obvious to everyone and said by no one, the record names the avoided decision beside the verdict. **Sibling call — fix-the-bottleneck:** when a role whose verdict is does-not-fit or empty is the operation's binding constraint — the thing everything else waits on — the finding hands off to fix-the-bottleneck, which sequences the work of removing it. This skill names the constraint; that skill orders the attack on it.

### Step 4 — The resourcing rule

For each critical role, do the arithmetic the frame insists on. The human version of the claim — top performers at four to eight times average output, against pay that rarely needs to double — reaches this skill as a frame, graded in the evidence file, not as a measured fact about agents. The agent arithmetic stands on the operation's own numbers: what the role is given (the model's capability tier, the budget it may spend, the context and data it may reach, the tools it may use, the time and retries it is allowed) against what the role's output is worth and what its failures cost — the owner's re-checking time, the escalations, the runs redone, the customers who saw the weak output. So the record states, per critical role: the setup it runs on, and the setup its output justifies. A critical role resourced at the cheapest tier is recorded as the expensive option, because it buys capped output at the role where output multiplies, and sends the bill to the results line and the owner's hours. Resourcing is not only the model — the record also notes the non-model terms: the context and data the agent can reach, the tools on its belt, the authority it holds — but the model tier is the term owners flinch at, so it is the term the record prices. The arithmetic worked slowly, including where the money comes from, is in [`references/the-resourcing-math.md`](references/the-resourcing-math.md).

### Step 5 — The selection standard

For every critical role that is empty, or whose verdict starts a rebuild: select agents and models that have already performed at the size being grown into — on workloads of the role's actual shape, at the target's volume — and test before trusting: a trial run on the role's real work, graded against the role's outcomes, before the role is handed over. The 10x version of an operation is not run by the 1x version's setups stretched thinner. RACER doubles as the standard for the candidate: grade its trial record against the four questions — what it did, not what its documentation promises. For an agent, the rebuild question is the reference check: would the operators who ran this model or setup before, at this scale, choose it again first? Their answer, and the trial record, are the evidence the record carries.

### Step 6 — Human-held roles, and the close

Where a critical role is held by a person rather than an agent, the same audit applies, unchanged in shape — RACER was built for people, and its original wording is the wording there: rehire, not rebuild. The role still owns an outcome; the holder is graded on autonomy, clarity, and results from their record in the role; and the resourcing rule reads as the pay rule — a critical person's role paid at or below market is the same defect as a critical agent role on the cheapest model, priced the same way. The translation in full, including the pay arithmetic and the worked case behind it, is in [`references/the-human-translation.md`](references/the-human-translation.md). Close the record with the **change triggers**: the events that force a re-run — the strategy changing, a critical role emptying, a fits-with-tuning deadline passing unmet, the target moving, a model generation landing that changes what a setup can do — and a review date.

## Calls on sibling skills

This skill does not run alone; the playbook is one playbook, and a skill calls the siblings its work needs, by name, at the step that needs them. The calls are steps, not suggestions:

- **Step 0 calls the-10x-rule** — when the roles serve a 10x target, that skill's target anatomy (outcome, measure, deadline, guardrails) supplies the outcomes the roles are drawn from, and the roles are drawn at the target's size.

- **Step 3 calls fix-the-bottleneck** — when a failed or empty critical role is the binding constraint, the finding hands off to the skill that sequences constraint removal; this run names it, that run orders the work.

- **Step 6 calls reference-checks** — inside the human translation: a person candidate for a critical role is verified through their references as evidence, with the rehire question asked directly; the hiring standard is only as good as the checking behind it.

## Output contract — the critical-agents record

Every run returns one record. The roles lead, because a reader should see what the strategy depends on before they read a single verdict.

```text
— The roles —
Strategy outcomes:    <the few outcomes the strategy depends on>
Critical roles:       <each critical role, the outcome it owns, and why its output compounds>
Record date:          <the date this snapshot was taken>

— The audit —
Role:                 <the role, named by its outcome — agents come second>
Agent:                <what runs in it: the agent, its model, its setup — or EMPTY>
RACER:                <R: pass / failed + evidence · A: … · C: … · R: …>
Verdict:              <fits / fits with tuning (what tuning, by when) / does not fit / empty>
Avoided decision:     <the decision being avoided about this role — or "none">
<…one block per critical role…>

— The resourcing read —
Setup vs justified:   <per critical role: the model tier, budget, context, and tooling it runs on — against what its output justifies>
Non-model terms:      <context and data reach, tools, authority — as they stand for critical agents>
Funding:              <where an upgrade's money comes from: the reallocation named — or "new budget, owner's call">

— The selection standard —
Open critical roles:  <each with: the target scale the agent or model must already have performed at, and the trial record — or "none open">

— Human-held roles —
Person-held roles:    <each critical role held by a person: its RACER grades in the original wording, and its pay read — or "none">

— Constraints and triggers —
Binding constraint:   <the failed or empty role that constrains the whole, if one does — and the fix-the-bottleneck handoff>
Re-run if:            <the named events that force a re-run>
Review date:          <when this record is next re-examined, trigger or not>
```

**Then run the writing pass. This step is a procedure, not a style reminder.** When a record ships in vendor register, the verdicts fill with template language — "optimization opportunity," "performance journey," "capability uplift" — and the record loses the plain statement of what fits and what does not that makes it usable.

1. **Humanizer.** Run the work-humanizer skill in rewrite mode over the record. Facts, figures, labels, and statuses never change in the pass. What changes is the register.

2. **Plain style.** Apply the writing-styles skill's plain rules to the result: short sentences, one idea each, numbers spoken the way a person says them, bold only on the few facts that matter. A verdict is written the way its owner would say it in a closed room, not the way a platform's release notes would.

3. **The gate.** The record is not done until the pass has run on the exact text being delivered.

**Field-test records carry one more requirement.** When a run is filed as a field test of this skill, the record opens with a plain section — the critical roles and the headline verdicts in short sentences a person would say out loud — before any working detail. The verdict sections themselves, the role verdicts and the verdict on the skill, are written plain in their own right: dense analyst prose with a plain summary pasted on top fails this contract. The plain-style rule applies by name to the human-read parts of a field-test record — the opening and every verdict. Working detail below the opening may stay as dense as the evidence needs.

## Limits and boundaries

- **The multiples are practitioner-cited claims about people, carried to agents as a frame — not measurements, not guarantees.** The 5%-of-roles and four-to-eight-times figures reach this skill as McKinsey findings about human performers, cited by a practitioner in talks, not as primary sources read for this package, and no source in this package measured them on agents. They justify doing the resourcing arithmetic; they do not predict what any individual agent or person will produce. A run that quotes a multiple as a promise about an agent has misused the frame, and the record must not.

- **RACER is a judgment instrument, not a measurement.** Four questions answered by an owner about what runs in a role, from the record the owner can see. It is sharp because hesitation counts, and it is still one judge's read — subject to every bias an owner has about setups they built, paid for, or announced. A verdict that matters should be checked against evidence a second reader can inspect — run logs, escalation counts, delivered results — and the record shows its evidence for exactly that reason.

- **The skill audits roles; it does not make build decisions.** Verdicts and evidence are the deliverable. Rebuilding, replacing, re-resourcing, and retiring decisions stay with the owner, who knows things no audit record holds. Where a role is held by a person, the same limit holds with more weight: people decisions carry legal and human weight, nothing in a record is legal advice, and a run never recommends deceiving or ambushing anyone.

- **A top performer is partly the system around them.** Performance does not travel perfectly: the standing research warning is the star who changes firms and falls to earth, because some of what looked like the person was the team, the tools, and the information around them. For agents the point is plain to see — an agent's output is made of its model, its instructions, its tools, its context, and the pipeline it sits in. The audit therefore grades the pairing of role and setup inside this operation's system — and where a role fails inside a broken pipeline, the record says the system is the finding, and the agent is not graded for it.

- **Concentration is not the whole staffing truth.** Most of an operation's work is real, necessary, and produced by the unmarked roles and whatever runs in them, together. A run that leaves an owner reading the uncritical majority as dead weight has misused the frame: the skill concentrates budget and attention where output multiplies; it does not rank worth, and it never recommends starving the roles the critical ones depend on.

- **Not fix-the-bottleneck.** That skill finds the constraint in a flow and sequences its removal, whatever the constraint is made of. This skill audits one kind of constraint — the critical role and what runs in it — and hands the finding over when the role is the binding one. A constraint that is a process, a policy, or a machine is that skill's ground from the start.

- **Not reference-checks.** That skill verifies a person candidate through independently sourced references, worked as evidence. This skill calls it inside the human translation (Step 6), for person-held roles and person candidates; agent selection is graded by trial runs and the rebuild question inside this skill, never by dressing a trial up as a reference check.

- **Not the-10x-rule.** That skill sets the target and audits the action level behind it. This skill draws the roles a target needs. A run of this skill at the current size, for a target ten times larger, produces roles for the wrong operation — which is why Step 0 calls the sibling when a 10x target is what the roles serve.

## Verification checklist

Before calling a run done, confirm:

- [ ] The roles were drawn from the strategy before any agent was named, and the drawing is recorded with its outcomes.

- [ ] The critical roles are a small set, each marked because its output compounds — not because its agent is the most visible or the most expensive.

- [ ] Every critical role carries a RACER audit answered from evidence, with hesitations recorded as failed letters and their reasons shown.

- [ ] Every critical role carries one verdict — fits, fits with tuning (named, dated), does not fit, or empty — and any avoided decision is named beside it.

- [ ] The resourcing read prices every critical role's setup — model tier, budget, context, tooling — against the output the role can return; the cheapest setup on a critical role is recorded as the expensive option.

- [ ] Every open critical role carries the selection standard: the target scale the agent or model must already have performed at, and its trial record.

- [ ] Person-held critical roles are audited with the same RACER shape in its original wording, and their pay is priced as the role's resourcing.

- [ ] The record names the binding constraint where a failed or empty role is one, and hands it to fix-the-bottleneck.

- [ ] The record is dated, its re-run triggers are named, and a review date is set.

- [ ] Only one version of the record exists — the operating record, verdicts and avoided decisions visible.

- [ ] The writing pass ran on the exact text delivered — humanizer, then plain style.

- [ ] If this run is filed as a field test: the record opens with a plain verdict section, and its verdict sections are written plain in their own right.
