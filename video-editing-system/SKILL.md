---
name: video-editing-system
description: "Edit talking-head video in three stages and gate every draft with deterministic checks plus layered model review, so no draft ships with a defect the creator has to find."
version: 0.1.0
author: Open skills contributors
license: MIT
metadata:
  tags: [video, editing, qa, review, production]
---

# <img src="assets/icons/film-01.svg" width="20" height="20" alt="" /> video-editing-system

A method for editing long-form talking-head video and proving each draft is clean before it reaches the creator. The core principle: a draft is not done when it renders; it is done when every check passes on the exact finished file, and the strongest reviewer has watched that file, not a proxy.

```mermaid
flowchart LR
  A["Raw take"] --> B["Stage 1: rough cut"]
  B --> C["Stage 2: tighten + trailer intro"]
  C --> D["Stage 3: B-roll"]
  D --> E["Deterministic gate"]
  E --> F["Layered review"]
  F --> G["Delivered draft"]
```

## When to Use

- "Edit this take into a draft."
- "Review this draft before I watch it."
- "Set up an editing pipeline for my videos."

Don't use for: short-form-only workflows (the caption and aspect rules differ), or live streaming.

## Edit in three stages

1. **Rough cut.** Silences, filler, and rambles that add nothing come out. Joins land on complete sentences or breaths.
2. **Tighten and build the intro.** Pace the cut up without crushing the natural pauses between sentences (a median sentence-join pause under ~0.3 s makes speech sound chopped). The intro is a trailer of the best bites, about 30 seconds, and it must never splice the speaker's introduction of themselves into a fragment of a later passage; restored context beats a tighter runtime.
3. **B-roll, only after stage two is approved.** Inserts run two to four seconds, always return to the speaker's face, and stay out of the trailer and the emotional peaks.

Cut on the speaker's eye-line: the on-screen angle is the camera the speaker is looking into, and angles switch every five to ten seconds. Cut first and render only what survives; rendering every angle in full multiplies the work by the number of angles.

## Measure sync per take, never assume it

Multi-camera recordings start their clocks slightly apart, so each camera file runs ahead of the program audio by a fixed offset that differs per camera and per take. Measure the offsets for each take (frame matching for the program angle, motion cross-correlation for the others) and apply them to the video seeks. Never reuse a previous take's numbers.

## The deterministic gate

No draft is delivered until a scripted check suite passes on the finished file. The suite, at minimum:

- No repeated footage: no two chunks overlap more than half a second of source range.
- Lip sync re-measured on the finished draft, residual at most one frame.
- Angle dwell at most twelve seconds.
- Duration within about a second of the plan.
- Audio levels in range after a single loudness normalization pass (do not stack effects under the normalization).
- Clean full decode, real motion on every camera angle used.
- Pause flow: sentence joins keep a natural median gap and few joins are very tight.
- No embedded subtitle stream on long-form (captions travel as a sidecar file; burned-in captions are for short-form only, bigger and bolder).
- Transcript containment: the draft's transcript is contained in the planned transcript above a threshold, which catches splices that drop or invent words.

A failed check sends the draft back for a fix. A draft is never delivered with a warning in place of a pass.

## Layered review, strongest last

Run the reviewers in this order, each on the exact final file:

1. **Deterministic measurements** (the gate above).
2. **A cheap vision model** as a fast screen over sampled stills and the transcript. Advisory only; log its scores.
3. **The editor's own review**: read the finished draft's transcript end to end and watch the draft. This layer owns verifying every model finding against the source files.
4. **The strongest available video model**, watching the finished file in slices, last. Its findings block the draft until resolved.

Two rules govern findings:

- **A strong reviewer's finding is presumed real.** Dismiss it only with positive evidence from the record that decides the question (the actual frames, an audio measurement, the source transcript), never with a plausible explanation. When the strong reviewer's record is better than the editor's judgment, the reviewer stands.
- **The audio is the deciding record for whether a word is present.** Comparing two transcripts against each other can falsely confirm a dropped word; listen to (or transcribe) the actual audio segment.

## Inserts: manifest, timing, occlusion

Every build that adds B-roll writes a manifest beside the draft: each insert's asset, treatment (fullscreen, card, or corner inset), start and end in draft time, and the transcript anchor it was timed to. The gate consumes the manifest.

- **Transcript timings drift on long takes.** Word timings from transcribing a long draft drift progressively late (measured: about +9 s by the twelve-minute mark). Verify insert timing against the plan transcript with drift correction, or by audio-envelope correlation, never against the draft transcript alone.
- **Fullscreen stills must be landscape and high-resolution** (source width at least the render width, aspect at least 1.5). Anything else gets the card treatment: solid background, tight crop, contrasting border. A portrait image pillarboxed into a fullscreen slot is a defect.
- **Overlays never cover the speaker's face or the content being shown.** If a shot has no empty space, fullscreen the insert when it qualifies or drop it. Corner insets stay small, about 15 percent of frame width.
- **Catalog every still** with its dimensions and eligibility (fullscreen, draft-resolution, card-only) before it can enter a build, and check the catalog before searching for a new one. Retired assets are named as retired so they are never reused by accident.

## Audio lessons

- If the edit concatenates many small audio segments, stream-copying them accumulates encoder priming drift (measured: ~28 ms per segment, ~10 s over a long video). Resample with an async compensator in the mix step.
- The program file's audio track is the master when per-camera files carry no usable audio. Check its peaks before the next take; a hot recording (peaks near 0 dB) should be turned down at the source.

## Delivery

Deliver with a checks table: one row per layer (deterministic gate, vision screen, editor review, strong-model watch), each with a status mark. A check that could not run is marked as not run, never shown as passed. State the draft's duration, what changed since the last draft, and which findings were fixed versus cleared with evidence.
