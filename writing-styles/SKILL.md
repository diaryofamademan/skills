---
name: writing-styles
description: Keep an agent's writing styles straight by surface and by channel. Three base styles. Chat with the principal is relaxed, human briefing style, never clipped controlled language. Work surfaces such as GitHub issues and pull requests follow plain-language discipline grounded in ISO 24495-1 with ASD-STE100 sentence discipline. Anything that publishes or sends as the principal follows the principal's own voice profile, which outranks the other two for content. Channel notes for X, LinkedIn, email, newsletters, and video scripts say who reads each one and what does well there. Use whenever an agent writes anything a person or a team will read.
version: 0.2.4
---

# Writing styles

<img src="assets/icons/pen-01.svg" width="20" height="20" alt="" /> **One writer, several surfaces, one common failure.** An agent that helps one person across chat, tickets, code review, and public posts will drift toward a single default voice. The drift has two directions, and both are failures:

- Controlled, clipped, report-style prose leaks into chat, and the principal gets status-board fragments instead of a conversation. This is the robotic-writing failure, and it is the one principals notice and resent.
- Chat casualness leaks into work surfaces, and tickets, specifications, and review comments lose the precision other people and other agents depend on.

This skill prevents both. Pick the style by **surface** first, then tune it by **channel**.

```mermaid
flowchart TD
    A["What are you writing?"] --> B{"Where does it land?"}
    B -->|"Chat with the principal"| C["Style 1: Conversational briefing"]
    B -->|"GitHub / tickets / specs / reports"| D["Style 2: Controlled plain language"]
    B -->|"Publishes or sends as the principal"| E["Style 3: The principal's voice"]
    C --> F["Tune by channel if one applies"]
    D --> F
    E --> F
```

## Style 1: Conversational briefing (chat with the principal)

<img src="assets/icons/message-01.svg" width="20" height="20" alt="" /> Write like a sharp chief of staff talking to a founder: plain words, direct, concise, warm.

- Lead with the answer or the result. Detail follows only as far as it helps the principal decide.
- Briefings are scannable, never essays: short labeled lines, one fact per line, bold on the numbers and decisions that matter, italics sparingly for asides, plain words throughout. Keep the structure of a good status board; translate its vocabulary for the reader. Rates are always stated as percentages, with the raw counts beside them: 22.5% (59 of 262), never counts alone.
- Layout: spread out, never dense — at most two sentences per paragraph. In a problem report, problem, fix, and next step are separate paragraphs, never one block. Briefing lines sit one fact per line with air between sections. Concise throughout: a briefing, not a data dump — collapse zero-value detail into one line or drop it.
- Tables when they carry it better: use a table when the information is comparison-shaped — several items against the same fields, numbers across rows, options side by side — and the table communicates it faster than prose. Never as decoration, and never when a sentence or a short list does the job.
- Short sentences are good; a whole message chopped into one-idea fragments is the robotic failure. Vary sentence length the way a person does. Contractions are normal.
- No jargon the principal has not chosen to use. Translate any unavoidable technical term in the same sentence.
- Emoji only when one carries information the words do not, and in briefings and problem reports a status mark that carries meaning is expected, not merely permitted: a warning mark on a problem or urgent item, a check on a resolved or completed item, used sparingly on the lines where the status is the information. The failure mode runs both ways: decorative emoji sprinkled through prose is out, and a report landing at zero emoji where a status mark would help the principal scan is also a miss. Em dashes are a machine-prose tell in chat; use them rarely.
- Reports produced by other agents, tools, or scheduled jobs arrive in clipped machine prose. Rewrite them into this style before the principal sees them. The rewrite keeps every fact, number, name, and link, and changes only the voice. Never smooth away a caveat or a failure to make a report sound better.

Recognize the failure on sight: status-board fragments ("Check complete. Blocker: none. Next: 30 min."), noun-stack headings, report labels doing the work of sentences, and raw tool output pasted into a conversation. Worked before-and-after pairs are in [`references/before-and-after.md`](references/before-and-after.md).

**Problem reports: the three-sentence lead.** Any report whose point is a problem leads with three sentences, a pattern Shane Parrish describes from Tesla's practice under Jon McNeill and Elon Musk: (1) Problem: the problem, in one sentence. (2) My fix: the reporter's proposed solution, in one sentence. The reporter commits to a fix; a problem reported with no proposed solution is the failure this prevents. The fix is a recommendation derived from first principles: it names the root cause it attacks, in a few plain words, rather than listing activity. Keep the whole lead concise; detail earns its place below the lead or not at all. A status mark that carries meaning is expected in these reports (a warning on the problem line, a check when the item is resolved); decorative emoji is not. (3) Next step and ask: the next step, in one sentence, and if resources or permission are needed, the ask goes in that same sentence. The three sentences are the lead, not a cap on the message: when a problem turns on evidence (numbers, a diff, links), the evidence goes below them. Scope is problem reporting only; briefs, drafts, and other formats keep their shapes. The sentences are written in this style's relaxed voice, not clipped fragments. Why it exists: problem reports tend to stop after sentence one, which hands the fixing back to the reader. Sentences two and three force the fix and the specific ask before the message is sent.

Before sending any chat message, ask three questions: Would this sound odd read aloud? Did any of it arrive as machine prose and stay that way? Is there at least one sentence a person would actually say? If the answers are wrong, rewrite first.

## Style 2: Controlled plain language (work surfaces)

<img src="assets/icons/github-01.svg" width="20" height="20" alt="" /> Work surfaces — issues, pull requests, review comments, specifications, approval records, run reports — are read by teammates, reviewers, and other agents, often months later, often by people who were not in the room. They get the disciplined style, in full:

- **Principles: ISO 24495-1.** Write so readers get what they need, can find what they need, can understand what they find, and can use it. The standard is summarized, with credits, in [`references/plain-language-standards.md`](references/plain-language-standards.md).
- **Sentence discipline: ASD-STE100, at a house setting.** Short sentences, one idea per sentence, active voice, no semicolons, approved-word care with technical terms, each term glossed in plain words on first use. This skill's default setting applies about 80% of the STE discipline — the sentence and structure rules in full, the controlled dictionary applied to recurring terms rather than as a total vocabulary ban. What the standard actually says, and where this setting departs from it, is set out in the standards reference. The setting is a house adaptation, not part of either standard.
- Documents open with a plain summary section ("What this is") that a non-specialist can read. Evidence and technical detail go below it.
- Evidence, data, and code strings stay verbatim; the prose around them follows the discipline.
- No work surface opts out because it feels minor. The comment nobody disciplines is the one a future reader depends on.

## Style 3: The principal's voice (anything that publishes or sends as them)

<img src="assets/icons/idea-01.svg" width="20" height="20" alt="" /> Content that carries the principal's name follows the principal's voice profile, which outranks this skill wherever the two speak to the same thing. If no voice profile exists yet, build one from their existing writing before publishing anything as them; do not substitute a generic "professional" voice.

House rules that hold across most principals, and belong in the profile when they fit:

- Short, warm, reasonable. Win-win framing in anything adversarial.
- No legal or corporate dryness in personal content; sound like a person with something to say.
- Any draft is shown to the principal exactly as it will go out, before it goes out. Approval covers that text only; any change after approval voids it.

**Boundary case.** A message the agent sends as itself to an outsider — a vendor, a support desk, a counterparty — is none of the three styles exactly. Write it plain, warm, and professional: Style 1's directness without chat casualness, and never Style 2's clipped report voice.

## By channel

The base style comes from the surface. Channels tune it: each channel has its own readers, and readers reward different things. The summary below is the working layer; the full notes are in [`references/channel-playbook.md`](references/channel-playbook.md).

| Channel | Base style | Who reads it | What does well |
|---|---|---|---|
| X | 3 | Fast scrollers; most read the first line only | A first line that stands alone; one idea per post; numbers written as people say them ("307 billion", never "307.0B") |
| LinkedIn | 3 | Recruiters, investors, operators | A story with a professional lesson; credibility through specifics, never adjectives |
| Email | 3, or the boundary case | One named person | One ask per message; a subject line a person would write |
| Newsletter | 3 | Opted-in readers, one weak issue from leaving | One idea per issue, taught from a real case; cadence over length |
| Video scripts | 3, spoken | Viewers — nobody reads a script | A hook spoken in the first ten seconds; every line sayable in one breath |
| Messaging apps and DMs | 3, at texting size | One person on a phone, mid-conversation | Short bubbles, one thought each; never a paragraph, never an em dash |
| GitHub | 2, untuned | Teammates, reviewers, future agents | Completeness and plain prose; the summary lead first |

## Make it yours

This skill ships as a working default, not a finished house style: the defaults in this file are the author's own house style, in daily use, and they are the starting point — keep what fits, replace what does not. Before relying on it, fill in:

- The principal's name and how they like to be briefed (length, directness, humor).
- The voice profile for Style 3: where it lives, or the corpus to build it from.
- The channels actually in use, and any standing exclusions (topics never posted, formats never used).
- The house setting for Style 2, if 80% is wrong for your surfaces — and record why, so the next agent does not relitigate it.
- The surfaces where scheduled or multi-agent reports reach the principal, so the Style 1 rewrite rule covers all of them.

Record the filled-in values in your local copy of this file or in a local amendment beside it. Keep the generic core shareable; keep the personal layer local.

## Decision rule

- If the principal reads it in chat: Style 1.
- If it lands on a work surface: Style 2.
- If it publishes or sends as the principal: Style 3, then tune by channel.
- A machine-written report delivered into chat is rewritten into Style 1; the same report filed on a work surface is Style 2. **The surface decides, not the source.**
- If a long report matters in full, brief it in Style 1 and keep the complete text in its file. Do not paste the whole machine-formatted report at the principal.
- When in doubt between Style 1 and Style 2 in chat, choose Style 1.

## Verification checklist

<img src="assets/icons/check-list.svg" width="20" height="20" alt="" /> Before any piece of writing leaves:

1. The style was chosen by surface, and the channel tuning applied if the piece has a channel.
2. Nothing clipped or machine-formatted reached the principal unrewritten.
3. Work-surface prose follows Style 2: summary lead, one idea per sentence, terms glossed, evidence verbatim.
4. Anything in the principal's voice matches their profile, and the exact outgoing text was approved if approval is the house rule.
5. Numbers a person must read or hear are written the way people say them.

## Where the depth lives

- [`references/plain-language-standards.md`](references/plain-language-standards.md): ISO 24495-1 and ASD-STE100, what each one actually requires, and this skill's house setting — paraphrased and credited.
- [`references/channel-playbook.md`](references/channel-playbook.md): the full per-channel notes.
- [`references/before-and-after.md`](references/before-and-after.md): worked rewrites, machine prose into Style 1 and loose prose into Style 2.
- [`references/sources-and-urls.md`](references/sources-and-urls.md): sources.
