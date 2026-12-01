---
name: the-the-80-20-principle-principle
description: "Use when a result matters and too many things claim to drive it: the run names one result and its measure, ranks its drivers from data — a ranking without measurement is labeled a guess — takes the top slice, and recurses into it two to three levels, from the 20% to the 4% to under 1%, until the surviving item is specific enough to act on this week. It then writes the other half of the deliverable: the cut list, with a disposition for everything outside the slice and the resource each cut frees, and closes by reallocating that resource onto the surviving item, zero-based, amounts named."
version: 0.2.0
author: Open skills contributors
license: MIT
metadata:
  tags: [the-80-20-principle, pareto, concentration, focus, cut-list, reallocation, strategy]
---

# <img src="assets/icons/search-01.svg" width="20" height="20" alt="" /> The 80/20 Principle

> **How to read this**
>
> - **Agents:** Follow **Agent guardrails** and the **Core procedure** literally. One result per run. Every ranking is measured or labeled a guess. A run is not finished until the cut list is written and the freed resource is reallocated.
>
> - **Humans:** Read **The one idea**, then the output contract. If a focus plan you are shown has no cut list, it is a wish wearing a strategy — send it back.
>
> - **Index:** [`references/README.md`](references/README.md) · **Public overview:** [`README.md`](README.md)

**Not a substitute for the underlying work.** This skill measures where a result concentrates and recurses into the concentration. It does not decompose a problem to its bedrock facts (the first-principles-thinking skill's ground), sequence a flow through its constraint (the fix-the-bottleneck skill's ground), or set a goal and its driver math (the the-10x-rule skill's ground). See **Limits and boundaries**.

```mermaid
flowchart LR
  A["0. Name the result<br/>one result, one measure"] --> B["1. Rank the drivers<br/>from data, or labeled a guess"]
  B --> C["2. Take the top slice<br/>the few that carry the result"]
  C --> D["3. Recurse<br/>20% to 4% to under 1%"]
  D --> E["4. The chilies test<br/>specific enough to act on"]
  E --> F["5. The cut list<br/>dispositions, freed resource"]
  F --> G["6. Reallocation<br/>zero-based, onto the survivor"]
  G --> H["7. Handoffs and triggers<br/>what happens next"]
```

## Sources

Full credit table: [`references/the-evidence.md`](references/the-evidence.md). The pattern is Vilfredo Pareto's observation (1896–97) that distributions of land and income concentrate, named a principle by Joseph Juran (*Quality Control Handbook*, 1951) as "the vital few and the trivial many." The recursive use — apply the split to the split, several levels down — is consulting practice, carried here by Eric Partaker's published account of his McKinsey training and his own businesses. The reallocation close rests on consulting research on budget movement, reported secondhand and graded as such. The pattern is a prompt to measure, not a law of nature, and the skill grades it as one. Richard Koch’s *The 80/20 Principle* (1997) gave the pattern its popular form and its working distinction: 80/20 Analysis, the backward-looking measurement of a record, against 80/20 Thinking, the forward-looking hypothesis that says where to measure next. This skill’s measured rankings are the Analysis half; its labeled guesses are the Thinking half, marked as guesses until they are measured.

## When to use

- **A result with too many claimed causes.** Profit, satisfaction, delay, defects, growth — a number that matters, with a dozen candidate drivers and attention spread evenly across all of them. The run measures which few carry it.

- **A focus decision.** A team, a budget, or a week is about to be allocated. The run says where the allocation concentrates, what stops getting any, and where what is freed goes.

- **A recurring problem that will not die.** Complaints, failures, support load, rework. Applied to problems instead of results, the recursion finds the handful of recurring causes behind most of the pain.

- **Before a bottleneck run.** Fix-the-bottleneck sequences work on a flow constraint. When nobody yet knows which item the flow turns on, this run finds the candidate — measured, not guessed — and hands it over.

## When NOT to use

- **When the distribution is the point.** Some work is valuable because it is broad: coverage, safety checks, the long tail a platform exists to serve. A run that "finds" concentration there and cuts the tail has destroyed the thing it was measuring. The guardrails step exists to name this before the ranking starts.

- **On unmeasured ground, presented as measurement.** If the data to rank a level does not exist, the level is labeled a guess and the run says what measurement would settle it. A run that needs the appearance of rigor more than the fact of it should not be commissioned.

- **As a cutting license.** The cut list is bounded by guardrails named up front — legal duties, safety, commitments already made, the load-bearing unglamorous work. A run commissioned to justify cuts already decided will produce a record that says so, in the guardrails line, where the disagreement belongs.

- **On a person.** Ranking what a person spends effort on is this skill's ground; ranking people is not. Which seats carry a company's value is the 10x-seats skill's question, under its own rules.

## Agent guardrails

1. **One result per run, named with its measure.** A run about "the business" ranks nothing. The result is one number — profit, satisfaction, cycle time, defect count — over a named period, and every driver is ranked by its share of that number.

2. **Concentration is measured, never assumed.** Each level's ranking comes from data the run can point to. A level ranked without measurement is labeled a guess, in the record, at that level — guesses are allowed as starting points and forbidden as findings.

3. **No concentration found is a valid result.** Some distributions are flat, or close to it. When the measurement says the result does not concentrate, the record says so and the run stops: a flat result is a finding, and it routes the work elsewhere — it is never massaged into a slice.

4. **Recurse until the item can be acted on.** One application of the split is a starting point, not a finding. The run goes two to three levels down — 20%, then 4%, then under 1% — and stops only at the chilies test: an item specific enough that someone can act on it this week.

5. **The cut list is half the deliverable.** Everything outside the final slice gets a disposition — stop, hand off, simplify, automate, or refuse to add — and the resource each one frees is named and sized. A run that names a focus and cuts nothing has done half its work.

6. **Freed resource is reallocated in the same record.** Zero-based: the freed hours, money, and attention are moved onto the surviving item with amounts named, not released into the general pool, where they evaporate into the spread the run was called to end.

7. **Guardrails are named before the ranking.** What must not be cut — duties, commitments, load-bearing maintenance, the tail that feeds the head — is recorded up front, and the cut list respects it or the record says plainly where it does not and why.

8. **One record, shown whole.** The record shown to a team, a board, or a partner is the operating record: the guessed levels labeled, the flat results included, the cuts and their costs visible. A cleaned variant for an audience is a claims violation, the same rule this family of skills applies to canvases and verdicts.

## The one idea

Results are not spread evenly across their causes. In system after system — land, income, defects, customers, complaints — a small share of the causes carries most of the result. That much is the slogan everyone knows, and on its own it changes nothing, because a 20% slice of a business is still far too big to act on. The working idea is the recursion: apply the split to the split. The 20% has its own 20%, and that 4% has its own — and two or three levels down there is an item small enough to name, specific enough to fix, cheap enough to test this week: in the worked example, not "food," not "taste," not even "the salsas," but the dried chilies inside them. The second working idea is the one most focus exercises skip: concentration found is only half the value. The other half is subtraction. Everything outside the final slice is consuming the resource the surviving item needs, so the run writes the cut list — what stops, what is handed off, what is simplified — and moves what it frees onto the survivor. Focus is not a decision about what matters. It is a decision about what stops, and where what stops was spending goes.

## The evidence in brief

Every load-bearing claim is labeled here; the full table, with grades and limits, is in [`references/the-evidence.md`](references/the-evidence.md).

- **The pattern is real in many distributions, and it is not a law.** Pareto observed concentration in land ownership and income in the 1890s; Juran found the same shape in manufacturing defects and named it. But the split is rarely 80/20 exactly — real rankings come out 90/10, 70/30, 99/1, and sometimes flat. The numbers in the skill's name are a mnemonic. What a run relies on is never the ratio; it is the measured ranking in front of it.

- **The recursive use is practitioner practice, labeled as such.** Applying the split several levels down is how Partaker reports McKinsey teaching it, and his restaurant case is a published first-person account. It is a discipline with anecdotes behind it, not a studied method, and the skill never presents it as more. Its value is checkable in any run: each level's ranking either measures or it does not.

- **The reallocation research is consulting research, reported secondhand.** Partaker reports McKinsey finding that about a third of companies move less than 1% of their budget year to year, and that heavy reallocators grow faster. The direction is plausible and the exact figures are not quoted in a run as fact. The close stands on plainer ground: resource freed and not reassigned is resource re-spread by default, which anyone can check against their own last budget.

- **The criticism is named, and carried in the open.** The source stories are winners' stories — survivorship again. Cutting has real failure modes: the tail sometimes feeds the head (small customers who refer the large ones, rare cases that teach the system), and some low-share items are load-bearing out of proportion to their share. The limits section states these at full strength. The skill's response is structural: guardrails named before the ranking, and every cut carrying its disposition and its freed resource in the open, where a bad cut can be argued with before it happens.

## Core procedure

### Step 0 — Name the result

Name one result and the measure that stands for it: profit per period, a satisfaction score, units shipped, defects, days of delay. One result per run — a run that tries to rank drivers of profit and satisfaction at once will rank neither. Name the period the measure covers; concentration is read off a period, and a different period is a different run. Then record the **guardrails**: what must not be cut or sacrificed in this run, named before any ranking exists to argue with. The method for choosing the measure is in [`references/ranking-from-data.md`](references/ranking-from-data.md).

### Step 1 — Rank the drivers from data

List the result's drivers — the factors that could carry it — and rank them by their measured share of the result. Customers by profit, products by margin, complaint types by volume, activities by the results they produced. The ranking is arithmetic on data the run can show. **Sibling call — check-your-premises:** a level ranked without measurement is labeled a guess, and the label goes in the record at that level; the call's discipline — a diagnosis closes on a mechanism read at the source, never on a label — applies to every level of the recursion. **Sibling call — first-principles-thinking:** when a level's drivers are themselves disputed — the parties cannot agree what the candidate causes even are — decompose the result to bedrock first: what the measure is actually made of, term by term, before any ranking is attempted.

### Step 2 — Take the top slice

Take the small share of drivers carrying most of the result — the top slice, whatever its measured size. If the ranking is flat — no slice carries a clear majority — the run stops here and records **no concentration found**: the result does not concentrate in these drivers, over this period, and that is the deliverable. If a slice does carry the result, it becomes the whole subject of the next step, and everything outside it waits for the cut list at Step 5.

### Step 3 — Recurse

Ask the Step 1 question again, inside the slice. What are the slice's own drivers, ranked by their share of the slice? Take its top slice. Repeat once more. Two to three levels in all: the 20%, then the 4%, then under 1%. Each level is ranked from data or labeled a guess, exactly as at Step 1 — a recursion built on a guessed level is marked as resting on that guess, all the way down. The recursion worked slowly, with its failure shapes, is in [`references/the-recursion.md`](references/the-recursion.md).

### Step 4 — The chilies test

Stop when the surviving item passes the chilies test: **specific enough that a named person can act on it this week, and small enough that the action is affordable to try.** "Improve the food" fails. "Fix the salsas" fails. "Source the dried chilies the salsas' flavor rests on" passes. If the item at the third level still fails the test, the run says so and recurses further or re-names the result at Step 0 — it does not dress a broad item in specific language and call the test passed.

### Step 5 — The cut list

Return to everything outside the final slice, at every level, and give each item a disposition: **stop** (it ends), **hand off** (someone or something else carries it, named), **simplify** (it continues, smaller, and the smaller shape is stated), **automate** (a system carries it, named), or **refuse to add** (the pending request for more of it is declined). Each disposition names the resource the item was consuming — hours, money, attention, slots — and its size. Items inside the guardrails from Step 0 are not cut; the list records them as held, with the guardrail that holds them. The cut list worked slowly is in [`references/the-cut-list.md`](references/the-cut-list.md).

### Step 6 — The reallocation close

Add up what the cut list frees. Then move it — onto the surviving item, in the same record, with amounts: this many hours a week, this much budget, this much of whose attention, starting when. Zero-based: every freed unit is assigned, because unassigned resource does not stay free; it is re-absorbed by the spread within a cycle. If the surviving item cannot use all of what is freed, the record says where the remainder goes and why — it does not quietly return it to the items just cut.

### Step 7 — Handoffs and re-run triggers

Close the record with what happens next. **Handoff — fix-the-bottleneck:** if the surviving item is a flow constraint — a step in a sequence whose rate limits everything downstream — hand it over by name; this skill found where the result concentrates, that skill sequences the work of relieving it. Then name the **re-run triggers**: the measure moving past a stated point, the period ending, a cut item's cost turning out to be load-bearing after all — and set a review date.

## Calls on sibling skills

This skill does not run alone; the playbook is one playbook, and a skill calls the siblings its work needs, by name, at the step that needs them. The calls are steps, not suggestions:

- **Step 1 calls check-your-premises** — every ranking either rests on measurement read at the source or is labeled a guess in the record. The premises gate is what keeps a recursion from compounding an unexamined first level into a confident under-1% answer.

- **Step 1 calls first-principles-thinking** — when a level's drivers are disputed, the result is decomposed to bedrock before ranking: what the measure is made of, term by term, so the parties rank the same list.

- **Step 7 hands off to fix-the-bottleneck** — when the surviving item is a flow constraint, the concentration work ends and the sequencing work begins, in that skill, with this record as its input.

## Output contract — the 80/20 record

Every run returns one record. The result and its ranking lead, because a reader should know what was measured — and what was only guessed — before they read a single cut.

```text
— The result —
Result:               <the one result this run is about>
Measure:              <the number that stands for it, and the period it covers>
Guardrails:           <what must not be cut or sacrificed — named before the ranking>

— The ranking —
Level 1:              <drivers ranked by share of the result — each share measured, or the level marked GUESS>
Top slice:            <the small share of drivers carrying most of the result, with its measured share — or NO CONCENTRATION FOUND, and the run stops>
Level 2:              <the slice's own drivers, ranked the same way>
Level 3:              <… — two to three levels in all>

— The surviving item —
Surviving item:       <the under-1% item the recursion lands on>
Chilies test:         <the action a named person takes on it this week — or "not yet specific," and what happens next>

— The cut list —
<each item outside the final slice>:  <disposition — stop / hand off / simplify / automate / refuse to add> — frees <the resource, named and sized>
<each guardrail-held item>:           held — <the guardrail that holds it>

— The reallocation —
Freed in total:       <the resource the cut list frees, summed>
Moved to:             <the surviving item — amounts named, zero-based, with a start>

— Handoffs and triggers —
Handoff:              <fix-the-bottleneck, if the surviving item is a flow constraint — or "none">
Re-run if:            <the measure moving past a stated point / the period ending / a cut proving load-bearing>
Review date:          <when this record is next re-examined, trigger or not>
```

**Then run the writing pass. This step is a procedure, not a style reminder.** When a record ships in workshop register, the answers fill with template language — "synergistic leverage points," "low-hanging fruit" — and the record loses the plain statement of what was actually measured that makes it usable.

1. **Humanizer.** Run the work-humanizer skill in rewrite mode over the record. Facts, figures, labels, and statuses never change in the pass. What changes is the register.

2. **Plain style.** Apply the writing-styles skill's plain rules to the result: short sentences, one idea each, numbers spoken the way a person says them, bold only on the few facts that matter. The surviving item is written the way its owner would say it out loud, not the way a strategy template would.

3. **The gate.** The record is not done until the pass has run on the exact text being delivered.

**Field-test records carry one more requirement.** When a run is filed as a field test of this skill, the record opens with a plain section — the surviving item and the headline cuts in short sentences a person would say out loud — before any working detail. The verdict sections themselves, the concentration finding and the verdict on the skill, are written plain in their own right: dense analyst prose with a plain summary pasted on top fails this contract. The plain-style rule applies by name to the human-read parts of a field-test record — the opening and every verdict. Working detail below the opening may stay as dense as the evidence needs.

## Limits and boundaries

- **Pareto is a pattern to test, not a law.** The 80/20 split is a mnemonic for "results often concentrate," not a ratio nature owes anyone. Real rankings come out every shape, including flat. A run that sets out to *find* an 80/20 will manufacture one — by choosing the period, the measure, or the driver list that produces it — and the guardrails against that are Steps 0 and 1: the measure and period are named before the ranking, and the ranking is arithmetic or it is labeled a guess.

- **Concentration is backward-looking.** Last period's ranking describes last period. Small slices are volatile: the customer who carried this year's profit may be one contract from leaving, and the under-1% item may matter because conditions that are already changing made it matter. The record is dated, its triggers are named, and a run treats its own output as a snapshot — which is why the re-run triggers are part of the contract, not an afterthought.

- **The tail can feed the head.** Some of what sits outside the slice is there for a reason the share column cannot see: small customers who refer the large ones, rare cases that teach the system its edge cases, the quiet maintenance that keeps the top slice alive. Cutting by share alone eats the seed corn. The guardrails step and the held lines in the cut list exist for this; a run that cannot say why a low-share item exists should find out before it cuts it, and the cut list records that check for any item whose absence would be hard to reverse.

- **Cutting is bounded by the user's guardrails.** Duties — legal, safety, contractual, promises already made — are not drivers to be ranked. They are named at Step 0 and held. A user whose real instruction is "cut regardless" is outside this skill's use, and the record says so rather than laundering the instruction into a ranking.

- **The source stories are winners' stories.** The restaurant case and the coaching cases are told by the person they worked for. Businesses that recursed to the wrong chilies, or cut a load-bearing tail, do not publish videos about it. The skill's answer is the same structural one this family uses: the stories supply the procedure's shape, and every run's findings must come from the run's own measurement.

- **Not first-principles-thinking.** That skill decomposes a problem to bedrock facts and rebuilds. This skill measures shares of a result across its drivers — a different operation, which borrows one decomposition at Step 1 only when the driver list itself is disputed.

- **Not fix-the-bottleneck.** That skill sequences work through a flow's constraint. This skill runs earlier and wider: where does the result concentrate, what stops, what gets freed. When the surviving item is a flow constraint, the handoff is made and this run ends; a concentration ranking, however good, never substitutes for the sequencing.

- **Not the-10x-rule.** That skill sets a goal and decomposes it into driver math. This skill takes a result as given and finds where it already concentrates. The two chain naturally — concentration first, then goal math on the surviving drivers — and neither does the other's job.

## Verification checklist

Before calling a run done, confirm:

- [ ] One result is named, with its measure and its period, and the guardrails were recorded before the ranking.

- [ ] Every level is ranked from data the run can show, or labeled a guess at that level — and a recursion resting on a guessed level says so.

- [ ] If the ranking was flat, the record says no concentration found and stops — no slice was manufactured.

- [ ] The recursion ran two to three levels, and the surviving item passes the chilies test in plain words — a named person, an action, this week.

- [ ] The cut list gives every item outside the final slice a disposition and names the resource it frees; guardrail-held items are recorded as held, with their guardrail.

- [ ] The reallocation sums what the cut list frees and moves it onto the surviving item, zero-based, amounts named — nothing quietly returned to the cut items.

- [ ] The handoff to fix-the-bottleneck is made when the surviving item is a flow constraint, and the re-run triggers and review date are set.

- [ ] Only one version of the record exists — the operating record, guessed levels and flat results visible.

- [ ] The writing pass ran on the exact text delivered — humanizer, then plain style.

- [ ] If this run is filed as a field test: the record opens with a plain verdict section, and its verdict sections are written plain in their own right.
