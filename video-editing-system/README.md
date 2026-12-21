# <img src="assets/icons/film-01.svg" width="20" height="20" alt="" /> video-editing-system (open skill)

**A draft is not done when it renders.** It is done when every check passes on the exact finished file — and when the strongest reviewer has watched that file, not a proxy of it. The usual way a video gets edited is the other way round: the draft ships, and the creator becomes the QA department, finding the chopped sentence, the mis-timed graphic, the splice that cut their own introduction in half. This skill exists to move every one of those finds earlier, into a gate the draft has to pass before anyone watches it for pleasure.

## <img src="assets/icons/presentation-01.svg" width="20" height="20" alt="" /> What this is

An open skill that an AI agent can run to edit long-form talking-head video: a three-stage edit (rough cut; tighten, with a trailer intro built from the best bites; B-roll only after the tight cut is approved), per-take sync measurement for multi-camera footage, a deterministic check suite that runs on the finished file, and a layered review that runs the strongest video model last, on the exact file that will ship.

```mermaid
flowchart LR
  A["Raw take"] --> B["Rough cut"]
  B --> C["Tighten + trailer intro"]
  C --> D["B-roll"]
  D --> E["Deterministic gate"]
  E --> F["Layered review"]
  F --> G["Delivered draft"]
```

Two rules do most of the work. A strong reviewer's finding is presumed real, and can only be dismissed with positive evidence from the record that decides the question — the actual frames, an audio measurement, the source transcript. And the audio is the deciding record for whether a word is present: two transcripts compared against each other can falsely confirm a dropped word, so the gate listens to the audio itself. Both rules were earned by drafts that shipped defects the checks of the day had talked themselves out of.

## <img src="assets/icons/target-01.svg" width="20" height="20" alt="" /> Who it is for

Creators filming talking-head video, editors cutting it, and agent pipelines doing either job. It fits a single-take, multi-camera setup best — the sync, insert, and audio lessons come from that shape — but the gate and the review layers apply to any long-form edit where a human's time is too expensive to spend finding machine-made defects.

## <img src="assets/icons/workflow.svg" width="20" height="20" alt="" /> Process at a glance

1. Measure the take's per-camera sync offsets; never reuse a previous take's numbers.
2. Stage 1, rough cut: silences, filler, and rambles out; joins on complete sentences or breaths.
3. Stage 2, tighten: pace up without crushing the natural pauses between sentences, and build the ~30-second trailer intro.
4. Get stage 2 approved before any B-roll is built.
5. Stage 3, B-roll: inserts from the catalog, each written into the inserts manifest with its transcript anchor.
6. Run the deterministic gate on the finished file; a failure goes back for a fix, never out with a warning.
7. Run the layered review: cheap vision screen, the editor's own watch and full transcript read, the strongest video model last.
8. Deliver with the checks table — a check that could not run is marked not run, never passed.

## <img src="assets/icons/check-list.svg" width="20" height="20" alt="" /> How to use with an agent

Point your agent at `SKILL.md` and hand it the take: the camera files, the program file, and the cut plan if one exists. The run returns the draft, the gate results bound to that exact file, the review findings with each one marked fixed or cleared with evidence, and the checks table. Nothing reaches the creator until the gate passes and the strongest reviewer has watched the delivered file itself.

## Folder map

| Path | What it holds |
| --- | --- |
| `SKILL.md` | The full method: the three stages, per-take sync measurement, the deterministic gate, the layered review and its two finding rules, inserts and the manifest, and the audio lessons. |
| `references/sources.md` | The source base: the method's own production measurements, stated as internal evidence, plus the FFmpeg and Whisper tooling references the pipeline is built on. |
| `references/README.md` | The index of the reference files. |
| `assets/icons/` | The Hugeicons free SVGs this skill uses, with the license and the icon mapping table. |
| `scripts/verify.sh` | The package checks: required files, frontmatter, sections, banned terms, README layout, changelog currency, diagram and icon rules. |

## <img src="assets/icons/link-01.svg" width="20" height="20" alt="" /> Sources and credits

Roots: the method's own production practice — a multi-camera talking-head workflow measured across ten drafts of a single take — and the open tooling it runs on, FFmpeg for measurement and rendering and Whisper for transcription. Each source is cited at the strength it carries, in `references/sources.md`. Icons are Hugeicons free (MIT), see `assets/icons/LICENSE.md`.

## Contributing

Suggestions, source links, and fixes are welcome via GitHub Issues or pull requests. Please read the repo's `CONTRIBUTING.md` for folder conventions and content rules before opening a PR, and run `scripts/verify.sh` before submitting.

## License

MIT. Part of the Made Man Playbook.

## Version

Current skill version: see `version` in [`SKILL.md`](./SKILL.md). History: [`CHANGELOG.md`](./CHANGELOG.md).
