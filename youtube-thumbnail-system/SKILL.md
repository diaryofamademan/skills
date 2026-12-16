---
name: youtube-thumbnail-system
description: "Design, build, and score YouTube thumbnails that earn the click: the one-person-one-object-one-text formula, cutout production, overlap and feed-size checks, and honest model scoring."
version: 0.1.1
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

## Text rules

- A condensed heavy display face (Anton is the working standard). Never a default system font; a generic font is the first thing that makes a thumbnail look amateur.
- At most three to four words, uppercase, and never a repeat of the title. The thumbnail text and the title do different jobs. Keep the text between half the title's character length and the title's full length.
- The key word gets the emphasis: reversed inside a solid highlight box, or set largest. On a colored background use white text with a thick black stroke; on white use black text with the key word black on a yellow box.
- Give the lines real spacing. A tight stack reads cramped, and the highlight box must never clip the line above it.
- **The overlap law: nothing overlaps.** Text never touches the face. Text never covers any part of the object. The object is fully visible. Verify with pixel margins (keep at least ~30 px between the text block and the object), not by eye at full size.

## Verify at feed size

A thumbnail is seen at roughly 200 to 320 px wide, next to a title, in a feed of competitors. Before presenting any design, shrink it to 320 px and confirm the words are legible and the three elements still read. A design that only works full-size does not work.

## Score, rank, then pick

Generate at least ten variations (faces, backgrounds, object placements), then score every finished design with a vision model on three questions:

1. Does it stand out among a hundred competing thumbnails?
2. Does it draw the eye?
3. Does it spark curiosity?

Composite is the mean. Present the full scored set, ranked, and let the human pick; taste overrules the model when they conflict, and the model's ranking inside a set is more reliable than its absolute numbers.

Calibration, measured over ~35 designs: thumbnails built from mid-conversation video stills plateau at a composite near 0.78 (stands out ~0.72, draws eye ~0.85, curiosity ~0.82). Layout changes stop helping once the formula is right. **Never soften the scoring questions to inflate the number**; the score is a quality bar, not a target to game. What breaks the plateau is the photograph, not the design: the channels with the strongest thumbnails pose for them.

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
