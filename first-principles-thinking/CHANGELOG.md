# <img src="assets/icons/link-01.svg" width="20" height="20" alt="" /> Changelog

## 1.5.6 — 2026-12-07

Package conformance pass, under the repo's CONTRIBUTING rule on diagrams and icons. The package gains its verify script (scripts/verify.sh): required files, frontmatter, sections, banned terms, README layout, changelog currency, and the diagram and icon checks. No procedure content changed.

## 1.5.5 — 2026-11-21

Sibling calls wired, under the playbook rule: a skill calls the sibling skills its work needs, by name, at the step that needs them. The four-skill pass shaped this skill at build time, but the procedure itself named no calls — a run could complete without ever taking them. Now they are steps: game-theory when actors' choices are the unknown, fix-the-bottleneck when the problem is a flow. The same pass tightened guardrail 14 (check the instruments): fetching a measurement through access already held for the work is the rule; extracting a credential, moving one, or searching beyond the subject's records is out — the boundary is now stated in the guardrail itself.

## 1.5.4 — 2026-11-19

The output standard now calls in the writing pass. Guardrail 11 states the plain rule, but a finished analysis that ships with the rule stated and the pass unrun still reads as an analyst's memo, and the reader skims the reasoning trace that carries the answer. The pass runs the work-humanizer skill in rewrite mode over the report, then applies the writing-styles skill's plain rules, and the report is not done until the pass has run on the exact text being delivered. Truths, floor math, evidence labels, and figures never change in the pass.

## 1.5.3 — 2026-11-16

Stop-the-scroll pass over the README. The opening now starts from the reader's question instead of describing the skill, and the README closes with a Get the skill block pointing to the skill's page on ianbalina.com, where the email form lives. No method changes.

## 1.5.2 — 2026-11-16

Public copy rewritten in plain spoken words; no method changes. The README opening, the marketplace description, and the listing lines were rewritten so a stranger can follow every line: short sentences, no compressed chains, no labels that assume context the reader does not have. Part of the eight-skill plain-copy pass Ian directed on 2026-11-16, after the skill pages were found to read as robotic.

## 1.5.1 — 2026-11-13

- **Wording fix, no method change.** The second-order pass shipped in
  1.5.0 under a coined name ("run the echo"). It is renamed for what it
  actually does: the step asks "and then what?", and the pass is called
  the second-order trace. Same two questions, same two horizons, same
  hunts, same labels. A step people cannot say out loud in plain words
  does not get used.

## 1.5.0 — 2026-11-13

Second-order thinking, folded in from Howard Marks rather than shipped
as a separate skill. The strategic half of second-order effects (a
player's response to your move) already lives in the companion
game-theory skill. The systemic half — consequences that are nobody's
move — lived nowhere. It lives here now.

- **Step 6 gains "and then what?"** After the first-order comparison,
  both options (rebuild and status quo) are traced two questions deep
  ("and then what?" twice) at two horizons (now, one cycle later).
  Three hunts by name: feedback loops and cycle position, non-strategic
  adaptation, and the status quo's own decay. If the second-order trace
  reverses the ranking, the trace wins and it shows which link did it.
- **Guardrail 15 — a first-order win is not a verified win.** Every
  chain link needs a mechanism and a confidence label (`follows`,
  `likely`, `possible`). A consequence without a mechanism is a worry
  and goes in the assumption list.
- **New reference: `consequence-chains.md`.** Second-level thinking
  (Marks, *The Most Important Thing*, 2011, and the Oaktree memos),
  the procedure and output table, the three hunts, two classic
  public chains (rent control; the good company whose price already
  contains its quality), a fictional worked mini-example with numbers,
  and how the step fails (chain theater, one-sided tracing,
  strategic spillover, infinite regress).
- **Output standard and checklist updated.** Comparison now carries the
  second-order trace for both options; the checklist verifies the trace
  was done, or states why the stakes justified only two lines.

## 1.4.0 — 2026-11-08

Four field lessons from a live cost analysis, each learned by a wrong line in the first draft:

- **Guardrail 12 — name what the money bought.** A platform charge was floored against seat prices when it was actually usage minutes from a retired setup. Purpose comes before price. An index against the wrong floor misleads more than no index.
- **Guardrail 13 — absence needs the whole record.** A charge was reported missing because the receipts lived in a second mailbox. Absence claims now name their source and scope, and read "not seen in this source" unless the record is complete.
- **Guardrail 14 — check the instruments first.** A usage split was called unobservable while an API key for that exact service sat in the credential vault. A measurement behind a login you hold is unfetched, not missing.
- **Output standard item 9 — the fix list carries owners.** Each fix now names its owner and blocker, marked `do-now` or `decide-first`. A fix with no owner is a wish.

Checklist gains four matching items.

## 1.3.0 — 2026-11-08

- **Guardrail 11 — write the output plain.** Field feedback: a trace that needs dense prose has failed at its job. Explanations, traces, and conclusions now follow plain-language discipline (ISO 24495-1, ASD-STE100 sentence habits): short sentences, one idea per sentence, active voice, plain words, no semicolons, jargon glossed on first use. One trace line = one sentence. Evidence and code strings stay verbatim. Checklist gains a plain-prose item.

## 1.2.0 — 2026-11-08

- **Reasoning trace added to the Output standard (new item 7).** Field feedback on the v1.1.0 test runs: the analyses reached conclusions a reader could not re-derive without trusting the author — the derivation was in the prose, not on the page. Now every load-bearing conclusion must show its chain (`Conclusion <- T2 + T4, floor lines 1-3, criterion: cost`), judgment steps are labeled `judgment`, and conclusions resting on demoted assumptions are flagged with the assumption's ID so the reader can dispute a single link instead of the whole report.
- Assumptions and fundamental truths are now numbered (A1..., T1...) in Steps 2-3 so the trace can cite them; verification checklist gains a trace item.

## 1.1.0 — 2026-11-08

Field-tested on live decision cases the day after release. The tests exposed five gaps in the skill's evidence discipline; this release closes them with general rules. The cases are kept as anonymized illustrations in `references/anti-patterns.md` section 9, not in the rules themselves:

- **Guardrail 8 — sources have owners.** Facts and terms migrate between parties in discussion; a claim in a comparison must name the source that states it, from its own document.
- **Guardrail 9 — statistics carry their sample.** A rating, average, or benchmark counts as evidence only with its sample size, source, and date; measured records and opinion are different evidence classes and neither may impersonate the other.
- **Guardrail 10 — price provenance.** Prices are labeled `published`, `quoted`, or unobservable-without-a-transaction; the third kind is an estimate until obtained, and obtaining it is a measurement.
- **Step 4 — watch the billing unit.** Composite billing units (per member-hour, per seat, per device) must also be expressed as elapsed-unit prices, and billed-unit totals checked against observation or flagged as never observed.
- **Step 6 — eligibility requirements before ranking.** A minimum bar is a requirement with an owner, named in the Step 1 problem statement; options failing it are parked, not ranked lower with caveats.
- Output standard and verification checklist updated to match.

## 1.0.0 — 2026-11-07

- Initial release of the `first-principles-thinking` skill: an operator's procedure for reasoning from first principles, built to the slim spec-size format (core procedure in `SKILL.md`, depth in `references/`).
- `SKILL.md`: when to use / when NOT to use (analogy and continuous improvement stay the right tools for incremental, low-stakes work), agent guardrails (evidence-or-demotion rule, no fabricated floors, constraints are not assumptions, cognitive-cost check, survivorship check), the seven-step core procedure — name the problem, list assumptions with sources, strip to fundamental truths with named evidence, cost decomposition with floor math and the idiot index, rebuild in The Algorithm's order, compare against the status quo, verify and decide — plus output standard and verification checklist.
- Add `references/musk-examples.md`: the rocket-materials and battery-cost decompositions worked step by step, with floor math and idiot index shown.
- Add `references/the-algorithm.md`: the five-step rebuild order (question every requirement, delete, simplify, accelerate, automate last) with corollaries, the idiot index, and the automate-what-should-be-deleted cautionary tale.
- Add `references/cook-and-chef.md`: the cook-vs-chef frame, Want box vs Reality box, the semantic tree, and guidance on when analogy is the right tool.
- Add `references/techniques.md`: Socratic questioning, the Five Whys, Cartesian methodical doubt, and the Feynman rebuild/teach test.
- Add `references/worked-examples.md`: non-rocket worked examples (media distribution from one principle, a business reduced to one principle, a machine recombined from three others) and a fill-in vendor-quote cost decomposition template.
- Add `references/anti-patterns.md`: fake first principles, over-decomposition, low-stakes misuse, survivorship bias, and optimizing what should be deleted.
- Add `references/sources-and-urls.md`: full paraphrase credit table for all primary, synthesis, and supporting sources, with URLs.
- Icons: mapping proposed in `assets/icons/README.md` using Hugeicons free SVGs (stroke recolor `#6E7FD6`); SVGs synced from upstream (stroke recolor only) and verified against the Hugeicons free set.
