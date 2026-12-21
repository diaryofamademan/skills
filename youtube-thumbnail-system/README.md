# <img src="assets/icons/youtube.svg" width="20" height="20" alt="" /> youtube-thumbnail-system (open skill)

**A thumbnail is an advertisement with half a second to work.** Nobody browses a feed; they glance across it, and the glance is the whole audition. Most thumbnails fail the glance for boring reasons: too many elements, a face too small to read, text that repeats the title, a generic font. This skill removes those failures as a procedure — one formula, a short list of design rules, a production technique for cutouts, and a scoring loop that ranks at least ten variations before a human picks, so the choice is made from evidence instead of taste argued in the abstract.

## <img src="assets/icons/presentation-01.svg" width="20" height="20" alt="" /> What this is

An open skill that an AI agent can run when a video needs a thumbnail, or when an existing thumbnail is not earning its click. It caps the design at three elements — one person, one object, one text — where the object carries the video's promise in physical form, checks the finished design at the size the feed actually shows, and scores every variation on standing out, drawing the eye, and sparking curiosity.

```mermaid
flowchart LR
  A["Video and title"] --> B["Promise object"]
  B --> C["10+ variations"]
  C --> D["Score and rank"]
  D --> E["Human pick"]
  E --> F["Feed-size check"]
```

The skill is honest about its ceiling, because the measurements forced it to be: thumbnails cut from mid-conversation video stills plateau at a vision-model composite near 0.78, and no layout change moves past it. What breaks the plateau is the photograph — the strongest channels pose for their thumbnails — so the skill builds a 30-second posed photo set into the filming session, before the take, and forbids softening the scoring questions to make the number prettier.

## <img src="assets/icons/target-01.svg" width="20" height="20" alt="" /> Who it is for

Creators and editors packaging long-form video: anyone whose thumbnail is currently a frame grab with the title pasted on it, anyone A/B-testing by gut feel, and any agent pipeline that generates thumbnails without a standard to check them against. If the video is not filmed yet, start with the posed photo set — it is the cheapest large improvement this skill knows.

## <img src="assets/icons/workflow.svg" width="20" height="20" alt="" /> Process at a glance

1. Name the promise, and pick the one object that carries it in physical form.
2. Choose the face: one emotion, at least 40 percent of the frame height, turned slightly toward the object.
3. Set one background: a single saturated color, or clean white with one graphic device behind the head.
4. Set the text: three to four words at most, never a repeat of the title, the key word emphasized.
5. Build at least ten variations.
6. Score every variation — stands out, draws the eye, sparks curiosity — and rank the set.
7. The human picks from the ranked set; taste overrules the model where they conflict.
8. Verify the winner at feed size (320 px) and against the overlap law before it ships.

## <img src="assets/icons/check-list.svg" width="20" height="20" alt="" /> How to use with an agent

Point your agent at `SKILL.md` and hand it the video (or its title and topic) and any stills or footage it may cut faces from. The run returns the ranked set of finished designs with their scores, the feed-size proof of the winner, and the note of which face and object each variation used. The pick stays with the human; the skill's job is to make sure the pick is made from a full, scored set rather than the first design that rendered.

## Folder map

| Path | What it holds |
| --- | --- |
| `SKILL.md` | The full method: the formula, the text rules, the overlap law, the feed-size check, the scoring loop and its calibration, the posed photo set, production technique, and the pitfalls. |
| `references/sources.md` | The source base: the MrBeast thumbnail breakdowns, YouTube's official tips, and the method's own scoring measurements, each with what the skill takes from it and where it is weak. |
| `references/README.md` | The index of the reference files. |
| `assets/icons/` | The Hugeicons free SVGs this skill uses, with the license and the icon mapping table. |
| `scripts/verify.sh` | The package checks: required files, frontmatter, sections, banned terms, README layout, changelog currency, diagram and icon rules. |

## <img src="assets/icons/link-01.svg" width="20" height="20" alt="" /> Sources and credits

Roots: the published MrBeast thumbnail breakdowns (wthumb.co, ytthumbnails.org, artiphik.com, thumbnailai.pro), YouTube's own Thumbnail & title tips, and the method's own scoring runs across roughly 35 designs for a single video. Each source is cited at the strength it carries, in `references/sources.md`. Icons are Hugeicons free (MIT), see `assets/icons/LICENSE.md`.

## Contributing

Suggestions, source links, and fixes are welcome via GitHub Issues or pull requests. Please read the repo's `CONTRIBUTING.md` for folder conventions and content rules before opening a PR, and run `scripts/verify.sh` before submitting.

## License

MIT. Part of the Made Man Playbook.

## Version

Current skill version: see `version` in [`SKILL.md`](./SKILL.md). History: [`CHANGELOG.md`](./CHANGELOG.md).
