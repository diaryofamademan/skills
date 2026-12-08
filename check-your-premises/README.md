# <img src="assets/icons/security-check.svg" width="20" height="20" alt="" /> check-your-premises (open skill)

Reasoning rarely fails in the reasoning. It fails in the premises — the claims a conclusion rests on that nobody checked, because they arrived wearing the clothes of facts: a label, a count, a dashboard, a confident summary.

**Check Your Premises** is the gate that audits the ground before anything is built on it. First-principles thinking questions the assumptions inside a problem as framed. This skill questions the frame: what a label means, what a number measures, what a source covers, what "done" actually names.

```mermaid
flowchart LR
  A["State the claim or the fix"] --> B["List its premises, stated and unstated"]
  B --> C["Verify each load-bearing premise at the record that decides it"]
  C --> D{"Every load-bearing premise holds?"}
  D -->|Yes| E["Proceed, and re-read the result live before calling it done"]
  D -->|No| F["Stop: name the failed premise and what it changes"]
```

Three rules do the work:

1. **A diagnosis closes on a mechanism, never on a label.** A counted class is a symptom measured. The diagnosis is the producing step, read at the source — the code path, the clause, the record itself.
2. **Nothing load-bearing stays "unproven" overnight.** A premise is verified, disproven, or escalated the day it is named.
3. **Done is a re-read, not an event.** A fix counts as done when its effect is observed live after it lands, in the measure it was meant to move.

Use it before stating a cause, before acting on a number that came from a summary, and before calling any fix finished. It is built to be called by other methods — first-principles thinking, bottleneck analysis, any diagnosis or report — as one hard step inside their procedure.

Full procedure, guardrails, and output standard: [`SKILL.md`](SKILL.md).
