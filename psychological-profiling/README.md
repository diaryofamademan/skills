# <img src="assets/icons/search-01.svg" width="20" height="20" alt="" /> psychological-profiling (open skill)

**How to build a profile of a person before you deal with them, from their own words and their record, with the evidence shown.** Governments have done this for eighty years before summits and negotiations. This skill does the business version: before you write to someone, meet them, or negotiate with them, you build a short profile that says what they want, how they decide, and how they talk. Every claim in it shows its evidence and how sure you should be.

## <img src="assets/icons/presentation-01.svg" width="20" height="20" alt="" /> What this is

An open skill that an AI agent can run, for the moment before first contact with a person who matters: a cold outreach target, a meeting you have to get right, a negotiation.

Most profiling you can buy is one of two things. A type label from a quiz the person never took. Or a confident write-up with no evidence shown, the way television profilers talk. This skill takes a different approach, borrowed from the one place profiling was a serious craft: the unit the CIA built to profile foreign leaders before summits. Its methods were later published, and the good ones are scored systems that run on a person's own words. This skill runs those, grades every claim, and answers three questions:

1. What can a person's own words and choices actually tell you, and how much is it worth?
2. Which of the famous profiling methods hold up, and which are theater?
3. How do you write the read down so it can be checked, scored, and corrected after you meet the person?

The profile is built from the person's spoken words first, because speech is the hardest thing to fake. Video and podcast interviews, panels, calls. Written posts count for less, because posts can be ghostwritten. What the person has actually done — built, bought, funded, left — counts most of all when it disagrees with their words.

## <img src="assets/icons/message-01.svg" width="20" height="20" alt="" /> Who it is for

| Reader | What they get |
| --- | --- |
| Founders writing to people they cannot afford to get wrong | A profile that picks the angle, the proof, and the ask for one specific person |
| Anyone walking into a meeting that matters | A one-page prep sheet: what they want, how they decide, what to say, what to avoid |
| Negotiators and deal-makers | Predictions about the other side, written down before the meeting, scored after it |
| Agents building dossiers for a human approver | An output contract: sources by tier, scored dimensions with confidence, the dossier, dated predictions, and the gaps stated plainly |

## <img src="assets/icons/workflow.svg" width="20" height="20" alt="" /> Process at a glance

```mermaid
flowchart LR
  A["0. Name<br/>the job"] --> B["1. Gather by<br/>the hierarchy"]
  B --> C["2. Score the<br/>dimensions"]
  C --> D["3. Write the<br/>dossier"]
  D --> E["4. State<br/>predictions"]
  E --> F["5. Apply"]
  F --> G["6. Update after<br/>contact"]
```

## <img src="assets/icons/presentation-01.svg" width="20" height="20" alt="" /> How to use with an agent

| Step | What to give the agent |
| --- | --- |
| Name the decision | The outreach, meeting, or negotiation this profile serves, and what a good outcome looks like |
| Point it at the words | Links to interviews, podcasts, talks, or transcripts of the person speaking; their writing if speech is thin |
| Let the hierarchy run | The agent ranks sources by how hard they are to fake and says when the evidence is too thin for a full dossier |
| Read the dossier, not a label | The return carries the scored dimensions with their evidence and confidence, the one-page dossier, and predictions you can check |
| Score it after contact | Tell the agent what the person actually did; the profile gets corrected, and its predictions get graded |

## <img src="assets/icons/link-01.svg" width="20" height="20" alt="" /> Folder map

| Path | What it holds |
| --- | --- |
| `SKILL.md` | The seven-step procedure, guardrails, output contract, and limits |
| `references/README.md` | Index of the depth material |
| `references/the-evidence.md` | The graded evidence: the CIA tradition, the scored methods, the language research, and the methods that failed checking |
| `references/scoring-the-dimensions.md` | How to score each dimension from words and record: what to look for, how to state it, how to set confidence |
| `references/dossier-format-and-example.md` | The one-page dossier template, and a worked example built from published research |
| `references/the-meeting-page.md` | The companion page for a specific meeting: deep questions, loop lines, the dosed disclosure, and the after-action rule |
| `references/type-grid.md` | The type grid of record, extracted from the owner's poster of the CS Joseph grid: all sixteen types with their descriptors |

## <img src="assets/icons/book-open-01.svg" width="20" height="20" alt="" /> Sources and credits

The method rests on published work. The at-a-distance tradition: Jerrold Post's CIA Center for the Analysis of Personality and Political Behavior and his 2003 volume *The Psychological Assessment of Political Leaders*, which publishes the center's methods. The scored systems inside it: Margaret Hermann's Leadership Trait Analysis, David Winter's motive scoring, and Peter Suedfeld's integrative complexity work. The personality anchor: the Big Five literature. The language research: Kosinski, Stillwell and Graepel (2013) and Youyou, Kosinski and Stillwell (2015) on reading personality from digital records, and Matz, Kosinski, Nave and Stillwell (2017) on matching messages to personality. The cautionary record: Snook and colleagues (2008) on criminal profiling's weak evidence, and the American Psychiatric Association's Goldwater rule on diagnosing at a distance. The prep-package layer added in 0.4.0 rests on practitioner doctrine and conversation research: the MICE and RASCLS recruitment-motivation frames (Burkett, *Studies in Intelligence*, 2013), the Admiralty Code's two-axis grading of sources and claims, and Charles Duhigg's *Supercommunicators* (2024), whose three conversation habits — deep questions, looping for understanding, dosed disclosure — the meeting page adapts. The MBTI layer added in 0.5.0 rests on John Beebe's eight-function model, Linda Berens' interaction styles and directing-versus-informing distinction, and Dario Nardi's neuroscience program — graded as the chain's one laboratory attempt — in CS Joseph's synthesis, which arranges them with David Keirsey's four temperaments on one grid; the line descends from Jung's *Psychological Types* (1921). Restored on the practical case stated by former CIA officer Andrew Bustamante — a fast shared language, used because it is practical — and graded in the evidence file as tradition as a shared language, weak as a measurement. Its descriptors come from one grid of record: the owner's poster of Joseph's grid, extracted in `references/type-grid.md`. Full grading: `references/the-evidence.md`. These are paraphrases and adaptations, credited; no source text is reproduced.

## <img src="assets/icons/legal-01.svg" width="20" height="20" alt="" /> Privacy, consent, and lawful use

This skill profiles real, identifiable people, and that carries duties no method can wave away.

- **The boundary is read-only, and public-or-shared.** A dossier is built only from material the person chose to make public or share with the user, and from what the user's own connected accounts legitimately show. It never goes around a privacy setting: the researcher never follows the person, never sends a friend or connection request, and never messages the person to get closer to the record (guardrail 4 in `SKILL.md`). What the user's accounts cannot legitimately see is logged as private and left alone.
- **One dossier, one decision.** A profile is a working model for the single decision it was built for. It is not a file to circulate, sell, or reuse against the person for purposes the decision never named.
- **No clinical labels.** The skill scores behavior, words, and choices. It never diagnoses, and it never infers a health condition from habits or photographs — the person's own stated words only (guardrails 2 and 10, the Goldwater line).
- **Honest use only.** Pressure points and persuasion levers exist to design honest approaches built from true material. Deception, impersonation, threats, manufactured pressure, and leaning on a genuine crisis in a person's life are out of bounds (guardrails 7 and 11).
- **Privacy law is the user's to satisfy.** Profiling a person is processing their personal data. Laws such as the GDPR and the CCPA may require a lawful basis, limit how long data may be kept, and give the person rights over their data — access, correction, deletion. This skill is a method, not legal advice: make sure the law that applies to you allows the profile before you build it, and honor any rights the person exercises.
- **Keep source material only as long as the decision needs it.** Transcripts, posts, and notes gathered for a profile are working files: store them with the same care as the dossier itself, and delete them when the decision is done. A dossier gone stale should be refreshed or discarded, not quietly reused.

## <img src="assets/icons/check-list.svg" width="20" height="20" alt="" /> Contributing

Improvements are welcome. The bar is evidence: a proposed change names its study or dataset, its size, and its year — or is labeled practice and argued on those terms. Scored profiles are the most valuable contribution there is: a dossier, its predictions, and what the person actually did.

## <img src="assets/icons/legal-01.svg" width="20" height="20" alt="" /> License

MIT. See the repository LICENSE file.

## <img src="assets/icons/calendar-03.svg" width="20" height="20" alt="" /> Version

0.6.4 — the type grid's source line no longer points at a photo file on the author's machine; guardrail 4 is rewritten under the owner's ruling of 2026-12-04 to make the connected route the preferred route, with the read-only limits stated beside it; Step 3's writing pass declares work-humanizer and writing-styles as required sibling skills; the source language is aligned with that ruling everywhere the skill states its source base; and the README gains a privacy, consent, and lawful-use section. See `CHANGELOG.md`.

0.6.3 — reader pages carry no internal language: the MBTI label is rewritten in plain words everywhere the skill fixes it, a reader-page language rule bans the skill's working terms (and test and version labels) from any page a reader sees, confidence prints as evidence in plain words, and no line is exempt — a fixed line that fails the rule is a defect in the skill, fixed in the skill. The worked example is swept to match, and pagination and spacing join the concise standard: the MBTI shorthand opens a new page, no section splits across pages, and dossiers breathe — another page, never tighter packing. See `CHANGELOG.md`.

0.6.2 — the MBTI layer rebased on Beebe, Berens, and Nardi, with CS Joseph cited as the synthesis; two determination rules written in (a stated type anchors; the four sides are mechanical, never read from behavior); and the practical layer required — every function, side, and grid descriptor carries its plain use line. See `CHANGELOG.md`.

0.6.1 — the stack diagram's layout fixed in the standard: in the visual dossier the eight functions render as compact full-width rows, and the two-column layout that squeezed the reads into a narrow strip is banned by name. See `CHANGELOG.md`.
