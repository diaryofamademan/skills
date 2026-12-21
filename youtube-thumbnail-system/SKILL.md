---
name: youtube-thumbnail-system
description: "Design, build, and score YouTube thumbnails that earn the click: the one-person-one-object-one-text formula, cutout production, overlap and feed-size checks, and honest model scoring."
version: 0.4.0
author: Open skills contributors
license: MIT
metadata:
  tags: [youtube, thumbnails, packaging, ctr, design]
---

# <img src="assets/icons/youtube.svg" width="20" height="20" alt="" /> youtube-thumbnail-system

A thumbnail is an advertisement with half a second to work. This skill is a complete, measured method for building one: the formula, the design rules, the production technique, and a scoring loop that ranks variations before anyone picks. It was distilled from building and scoring dozens of thumbnails for a single video until the design stopped improving.

```mermaid
flowchart LR
  A["Video and title"] --> B["Name the promise object"]
  B --> C["Build 10+ variations"]
  C --> D["Score and rank"]
  D --> E["Human picks"]
  E --> F["Feed-size check"]
  F --> G["Publish"]
```

## When to Use

- "Make a thumbnail for this video."
- "Why isn't this thumbnail working?"
- "Give me thumbnail options and rank them."

Don't use for: title writing alone (pair this with a titling pass; the two are one packaging job), or for Shorts covers, which follow the vertical rules of the short-form pipeline.

## The formula

At most three elements: **one person, one object, one text.** Nothing else competes.

- **The object carries the promise.** It is the video's premise in physical form: the racehorse for a video about betting on founders, the pile of money for a giveaway, the house for a renovation. Face-plus-text designs with no object are the most common failure; the object is what sparks curiosity.
- **The face is at least 40 percent of the frame height** and shows exactly one emotion, readable from across the room. A face turned slightly toward the object makes the viewer read a small story: this person saw that thing and felt this.
- **One background.** Either a single saturated color (red and electric blue test strongest) or clean white with one graphic device behind the head, such as a solid halo circle. Both work; saturated color buys a little more curiosity, white with a halo reads more premium. Pick per channel, then stay consistent.
- **The picture shows the setup and withholds the payoff.** If the thumbnail answers the question the title asks, there is no reason to click.

## The locked two-person template

When the video discusses a recognizable person, this layout is the house style. It was locked after roughly sixty tested designs, and it beat every other layout on the wall (combined average place 1.3 to 1.5 of 10, top-2 finishes in every run).

- **People:** the guest on the left, the creator on the right, both in color, both cutouts. Place each by its measured head position, never by the cutout's edges.
- **Field:** one full-bleed saturated color. Red is the locked color; black is the tested alternate. No halos, circles, or contrast shapes.
- **Grounding:** heads sit about 30 px from the top with a little breathing room, and the bodies run off the bottom edge. A figure that ends mid-frame floats, and floating reads as a mistake.
- **Text:** a stacked block in the center column, Bebas Neue, white, with the key word reversed black on a yellow box. The box is computed from the word's glyph box with the same padding on every side, so it covers the word evenly.
- **Centering:** the block sits at the midpoint between the guest's cheek and the creator's ear, measured on the eye-line band of the placed cutouts, not at the frame's center. The frame center and the middle between two faces are different points. After the measurement, the creator's eye gets the final nudge; if the creator says it leans, it moves.
- **Stack top offset:** the distance from the top of the frame to the first text line is a tuned parameter of the template, not a constant of the layout. The current value is 40 px, set when a later revision reduced all word widths to 0.9× and bought the top word breathing room (the offset moved from 12 px to 40 px).
- **Size trade:** bigger faces mean a narrower center column and a smaller font. Widen the gap by moving the heads apart, not by shrinking the faces below the grounding rule.
- **Gates, all checked in the build:** zero shared pixels between the text layer and either cutout; at least 12 px of clearance everywhere (test the text against the cutouts dilated by 12 px); the highlight box covers its word evenly.

**Solo variant:** when there is no guest, the formula above governs instead: the creator plus one object that carries the promise, the text on the opposite side, the same overlap and clearance gates.

## Text rules

- A condensed heavy display face (Anton is the working standard). Never a default system font; a generic font is the first thing that makes a thumbnail look amateur.
- At most three to four words, uppercase, and never a repeat of the title. The thumbnail text and the title do different jobs. Keep the text between half the title's character length and the title's full length.
- The key word gets the emphasis: reversed inside a solid highlight box, or set largest. On a colored background use white text with a thick black stroke; on white use black text with the key word black on a yellow box.
- Give the lines real spacing. A tight stack reads cramped, and the highlight box must never clip the line above it.
- **The overlap law: nothing overlaps.** Text never touches a face, and a face never covers text. Both stay fully visible, the way the Diary of a CEO thumbnails do it: faces at the edges, text in its own zone. This is a hard gate in the build, not an eyeball check: compose the text on its own transparent layer, intersect it with each cutout's alpha mask, and require zero shared pixels. If the count is not zero, shrink the faces and rebuild until it is. (Added after a round where several shipped candidates let the text bleed over the faces and the creator caught it by eye.)

## Verify at feed size

A thumbnail is seen at roughly 200 to 320 px wide, next to a title, in a feed of competitors. Before presenting any design, shrink it to 320 px and confirm the words are legible and the three elements still read. A design that only works full-size does not work.

## Pick the pass before generating

Use **triage** to judge existing titles and images, or produce a small shortlist. Keep the relevance, legibility, and no-overlap checks; label missing visual evidence and do not claim a wall-test result. Use **full bake-off** when the creator asks for full packaging research and approves the expected effort, review tools, and paid-call cap. The numbers below apply to full mode. At the cap, stop and report what was tested; never downgrade a required full pass to a claimed success. Give the funnel operator the ranked options, source promise, and chosen package for review, not an upload instruction.

## Score, rank, then pick

Generate at least ten variations (faces, backgrounds, object placements), then score every finished design with a vision model on three questions:

1. Does it stand out among a hundred competing thumbnails?
2. Does it draw the eye?
3. Does it spark curiosity?

Composite is the mean. Present the full scored set, ranked, and let the human pick; taste overrules the model when they conflict, and the model's ranking inside a set is more reliable than its absolute numbers.

**Reporting:** give every score by model, never blended into one number, and give scores as percentages (80%, not 0.803). Wall places are places, not scores: report them per model as the list of finishes and their average.

Calibration, measured over ~35 designs: thumbnails built from mid-conversation video stills plateau at a composite near 0.78 (stands out ~0.72, draws eye ~0.85, curiosity ~0.82). Layout changes stop helping once the formula is right. **Never soften the scoring questions to inflate the number**; the score is a quality bar, not a target to game. What breaks the plateau is the photograph, not the design: the channels with the strongest thumbnails pose for them.

## Bake off the title and thumbnail text

Packaging is two jobs: the image (the formula, scoring, and wall in this skill) and the words — the video title and the thumbnail text. The words get their own bake-off, run before the image is finalized:

- **Generate 100 candidates for each** — 100 titles and 100 thumbnail texts — including the incumbent as a control and verbatim quotes from the transcript as candidates.
- **Relevance screen before judging (a gate, not a score):** every candidate must name the episode's promise in words a stranger understands. Riddle or licence constructions are cut even if they would score well.
- **Score each survivor alone, with both decision models**, on three questions: click, curiosity, and clarity — where clarity tests that the click feels informed, not tricked: the words must not promise something the video does not deliver. Composite is the mean of the three; rank by the two-model average.
- **Report scores by model, as percentages**, never blended and never decimals. Present the top 10 and the top 3.
- **Titles and thumbnail texts are never wall-tested.** The wall test below is for thumbnail images only. Report the two test types separately, always; mixing them in one report confuses the read.
- **Optional second pass:** a de-personed rescore — strip first-person framing from the leaders and rescore — when the creator's role framing is in question. Measured: removing the first person cost most titles a few points and reordered the top 10.

Why both models for text, when image scoring is led by one: the benchmark verdict (one model stays the image scorer) is about images. For text, the split between the two models is itself the signal — one shipped control title scored 76% with one model and 24% with the other, and a one-model read would have called it strong. The process this bake-off replaces had picked, from 10 candidates, a title that ranked #44 of 100 at 50% and thumbnail text that ranked #61 at 58%; the bake-off replaced both before publish.

## The wall test (the real bar)

Isolated scoring flatters a design. The deciding test is a wall: nine real competitor thumbnails from the same niche (pull the actual thumbnail files from the platform) plus the candidate in one cell of a 5-by-2 grid, judged in context.

- Number the cells on a strip **below** each thumbnail, never on the art. A badge on the thumbnail can cover a word and silently invalidate the run; this happened, and the candidate was judged on a mangled design.
- Run at least three shuffles per candidate so position cannot decide the result, and judge with two different decision models when available; models have measurably different taste.
- Ask one question per cell: *this thumbnail is one of the two in the grid a scrolling viewer would most want to click.* Rank cells by that probability.
- A candidate **wins** when it takes a top-2 finish in at least two of three shuffles under at least one model. Report each model's standings separately; do not average two models into one verdict.
- Iterate the design against the wall, not against the isolated score: change one lever at a time (background saturation, face size, a recognizable second face, word count) and rerun.

Measured on a founder-advice wall (established channels, money and famous-face thumbnails): quiet white-background designs with abstract shapes (halos, highlight blobs) finished at the bottom under both models, however well they scored alone. The levers that moved a design into the top 2 were a full-bleed saturated background and a recognizable person the video actually discusses, placed opposite the creator. Abstract contrast shapes are decoration, not content; the background should be a color field or real content, never a shape whose only job is contrast.

## The posed photo set

Before filming, shoot about 30 seconds of thumbnail expressions: direct to camera, exaggerated single emotions (joy, shock, determination), a few poses. Cut the thumbnail face from that material, or from the highest-resolution camera file, never from a low-resolution draft render. Build this into the session checklist so it happens before every take, not as an afterthought.

## Production

- Cut the person out with a segmentation tool (rembg's human model works well) and erode the alpha by 1 px to kill edge fringe.
- Place the cutout by its **measured face-center coordinates**, never by bounding-box edges. Wide poses and microphone booms break box-based placement, and the face lands under the text.
- Prefer front-camera frames for cutouts. Side-camera frames include the mic boom, which becomes a giant black diagonal at thumbnail scale.
- Verify any object cutout before using it: compare its alpha bounding-box aspect against the source photo. Segmentation can silently keep only half an object, and a headless object reads as a mistake, not a hook.
- Grade the cutout up (roughly +25 percent saturation, +12 percent contrast, slight brightness) so the subject separates from the background.
- If a scoring call fails on one image (a content filter can trip on an image's encoding), re-encode the JPEG slightly, different dimensions or quality, and resubmit.

## Pitfalls

- Default or decorative fonts. One heavy condensed face, always.
- Text over the object, the face, or the bottom-right corner where the platform prints the duration.
- Two objects, two emotions, two ideas. Subtraction is the skill.
- A neutral, mid-sentence expression. It is the lowest-scoring face there is.
- Reporting a design as done from a full-size view. Feed size is the only view that counts.
