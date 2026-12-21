# <img src="assets/icons/message-01.svg" width="20" height="20" alt="" /> work-humanizer (open skill)

**Edit AI-sounding text so it reads like a careful person wrote it, without changing what it says or commits to.** Two modes. Rewrite: edit the text you are given. Interview: when a draft is AI-composed and thin, ask the writer 3-5 sharp questions and build the piece from their answers, in their words.

## <img src="assets/icons/presentation-01.svg" width="20" height="20" alt="" /> What this is

An open skill that an AI agent can run on work writing where the wording matters: sales and marketing copy, support replies, HR and legal letters, emails, docs, release notes, posts, landing pages. It is calibrated on measured differences between human and AI writing, and it is honest about the limit its own testing found: rewording an AI-composed draft does not change who composed it, so when the text has to be genuinely the writer's, the skill interviews instead of polishing.

```mermaid
flowchart LR
  A["Take the text, the notes, or the writer"] --> B{"Which mode?"}
  B -->|Rewrite| C["Edit the given text; facts and commitments unchanged"]
  B -->|Interview| D["Ask 3 to 5 sharp questions; build the piece from the writer's own answers"]
  C --> E["Final checks: reads like a specific person wrote it, for a specific reader"]
  D --> E
```

## <img src="assets/icons/message-01.svg" width="20" height="20" alt="" /> Who it is for

Anyone whose work ships as words: founders, marketers, support and success teams, operators writing HR or legal letters, and the agents who draft for them. If the text is already the writer's own and only needs a careful edit, use rewrite mode. If the draft was composed by a model from an outline, use interview mode.

## <img src="assets/icons/workflow.svg" width="20" height="20" alt="" /> Process at a glance

1. Pick the mode: rewrite when you have text, interview when the draft is thin or AI-composed.
2. Interview mode: ask 3-5 sharp questions, then build the piece from the writer's answers, in their words. Notes or a voice-memo transcript work as the source too.
3. Rewrite mode: edit the given text. Keep every fact. Invent nothing.
4. Work the tells, strongest first (the full lists are in `tells.md`).
5. Sound like a person, not a costume, and keep what is already human.
6. Apply the genre notes for the kind of writing it is.
7. Run the final checks, every time, including the mechanical sweep in `check.py`, and return what the mode promises.

## <img src="assets/icons/check-list.svg" width="20" height="20" alt="" /> How to use with an agent

Point your agent at `SKILL.md`. For rewrite mode, hand it the text and name the reader. For interview mode, hand it the topic and the writer; the agent asks the questions and builds the piece from the answers. The skill never promises a detector score: it promises text that reads like a specific person wrote it for a specific reader.

## Folder map

| Path | What it holds |
| --- | --- |
| `SKILL.md` | The full procedure: the two modes, the tells, the genre notes, and the final checks. |
| `tells.md` | The tell lists the mechanical sweep uses: stock AI vocabulary and the other counted signals. |
| `check.py` | The flag-only mechanical sweep the final checks name (stdlib only). It implements neither mode; the agent procedure in `SKILL.md` is the skill. |
| `assets/icons/` | The Hugeicons free SVGs this skill uses, with the license and the icon mapping table. |
| `scripts/verify.sh` | The package checks: required files, frontmatter, sections, banned terms, README layout, changelog currency, and the diagram and icon checks. |

## <img src="assets/icons/link-01.svg" width="20" height="20" alt="" /> Sources and credits

The method rests on the measurements described in `SKILL.md`, including the skill's own October 2026 detector test comparing rewrites of AI drafts against pieces built from the writer's own sentences. Icons are Hugeicons free (MIT), see `assets/icons/LICENSE.md`.

## Contributing

Suggestions, source links, and fixes are welcome via GitHub Issues or pull requests. Please read the repo's `CONTRIBUTING.md` for folder conventions and content rules before opening a PR, and run `scripts/verify.sh` before submitting.

## License

MIT. Part of the Made Man Playbook.

## Version

Current skill version: see `version` in [`SKILL.md`](./SKILL.md). History: [`CHANGELOG.md`](./CHANGELOG.md).
