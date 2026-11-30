# Ranking from data

Steps 0 and 1 of the procedure, worked slowly. Everything downstream — the slice, the recursion, the cut list — is priced off this ranking, so this is where a run is won or lost. A recursion built on a bad first level does not average out; it compounds.

## Choosing the result and its measure

One result per run. The test for the right result is that someone can say what would be different if it moved: profit, a satisfaction score, units out the door, days of delay, defects, churn. "Performance" and "the business" fail the test — they are bundles, and a bundle's drivers cannot be ranked because the bundle's parts pull against each other.

The measure is the number that stands for the result, and it must be named with its period: profit for the last four quarters, satisfaction across the last thousand orders, defects per production month. Two disciplines ride on the naming. First, the period is fixed before the ranking is seen; a period chosen after the ranking is a period chosen to flatter it. Second, the measure is the honest proxy, not the available one — if the result is customer satisfaction and the only number on hand is a star rating from a self-selected sliver of customers, the record says the measure is that sliver's rating, and the guess label attaches to any level the sliver cannot speak for.

## Guardrails before ranking

Before the drivers are listed, the run records what must not be cut: legal and safety duties, contracts and promises already made, the maintenance that keeps the current operation alive, anything whose loss would be hard or impossible to reverse. Guardrails are recorded first because a ranking has rhetorical force — once an item is seen sitting at 0.3% of the result, arguing for its life feels like sentimentality. The guardrail list is where that argument is had in advance, on the merits, before the percentages start doing the arguing.

## Building the driver list

The drivers are the candidate causes of the result: customers, products, channels, activities, complaint types, defect causes, projects. The list must be complete enough that the shares can sum to the result — a ranking over a partial list manufactures concentration by omission. If the parties dispute what belongs on the list, that dispute is the signal for the first-principles call in Step 1: decompose the measure itself — what is this number literally made of, term by term — and let the decomposition write the list.

Drivers should be at one level of granularity. "Email" ranked beside "the enterprise segment" mixes a channel with a customer class, and the shares stop meaning anything. If two natural lists exist (by customer and by product), they are two rankings; a run may do both, in sequence, and say which one the recursion follows.

## Ranking by share

Each driver's share is its measured contribution divided by the total, over the named period. Rank descending. Report the shares as measured — 63%, 41%, 12% — never rounded into the famous ratio. Where contribution cannot be divided cleanly (a result with joint causes), the run says how it allocated, or labels the level a guess. An allocation rule stated in the open is a method; the same rule applied silently is a manufactured finding.

## The guess label

A level ranked without measurement is labeled a guess, in the record, at that level. The label is not a confession of failure; most real runs have one guessed level, usually the deepest, where data runs out before specificity does. The label does three jobs. It tells the reader how far down the confidence goes. It names, implicitly, the measurement that would settle the level — and the record states that measurement explicitly when the level carries a cut. And it stops the compounding error: a chilies-level answer resting on two guessed levels is presented as resting on them, so the user can price the action accordingly — a cheap test first, not a contract signed.

The worked example carries an honest instance: at the food level, the source "thought it was probably taste" — a judgment, stated as one, between freshness, taste, and appearance. The run that followed was still worth doing, because the levels above and below it were looked at directly. The label is what made that visible.

## Failure shapes

- **The bundle result.** "Grow the business" ranked by department. Every department claims the growth; no share can be computed; the ranking is a negotiation wearing arithmetic. Fix at Step 0: one number, one period.

- **The opinion ranking.** Drivers ranked in a workshop, by seniority of advocate, then written up as analysis. This is the failure the guess label exists to catch: the ranking may even be right, but it is a guess, and the record must call it one.

- **The shopped period.** The quarter where the favorite driver shines, chosen after the fact. Fixed by naming the period first — and by the re-run triggers, which will catch the regression next period in the open.

- **The partial list.** Concentration manufactured by leaving the long tail off the spreadsheet. If the listed drivers sum to 60% of the result, the ranking's headline is the missing 40%, and the record says so.

- **The mixed list.** Channels, segments, and products ranked against each other on one axis. Shares of unlike things sum to nothing meaningful; split the lists.
