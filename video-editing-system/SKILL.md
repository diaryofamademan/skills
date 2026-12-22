---
name: video-editing-system
description: "Edit talking-head video in three stages and gate every draft with deterministic checks plus layered model review, so no draft ships with a defect the creator has to find."
version: 0.6.0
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

## Gate the filming materials before the shoot

Any deck or PDF the creator will film from is reviewed before filming, not after: send the file itself to the decision model (`google/gemini-decision-2` on the OpenRouter decisions endpoint, which accepts PDFs directly) and check it against the channel's brand rules, its banned words and claims, its facts (names, counts, figures — a renamed publication or a stale count survives every other check), its handles and links, and the stranger test: a cold viewer who knows nothing about the creator can follow every slide. Fix what the gate finds and re-render before the shoot. A deck defect found after filming costs the take; the same defect found by the gate costs a re-render.

## Edit in three stages

1. **Rough cut.** Silences, filler, and rambles that add nothing come out. Joins land on complete sentences or breaths.
2. **Tighten and build the intro.** Pace the cut up without crushing the natural pauses between sentences (a median sentence-join pause under ~0.3 s makes speech sound chopped). The intro is a trailer of the best bites, about 30 seconds, and it must never splice the speaker's introduction of themselves into a fragment of a later passage; restored context beats a tighter runtime. And if a passage cannot be joined at a clean sentence boundary with a natural pause, remove the passage whole; never splice it mid-thought to save it. The test is mechanical: after the build, every new join is one complete sentence boundary, verified at word level.
3. **B-roll, only after stage two is approved.** Inserts run two to four seconds, always return to the speaker's face, and stay out of the trailer and the emotional peaks.

Cut on the speaker's eye-line: the on-screen angle is the camera the speaker is looking into, and angles switch every five to ten seconds. Cut first and render only what survives; rendering every angle in full multiplies the work by the number of angles.

**Validate the cut plan before any render.** A plan that drops passages carries drop windows, and its chunk boundaries must exclude them: fail the plan if a chunk boundary falls inside a drop window, if a chunk overlaps a drop window at all, or if a drop window falls mid-chunk — a continuous render cannot cut there. Chunk ends sit at or before the window start and chunk starts at or after the window end, in source silence. After the build, verify every join at word level against the source transcript: each dropped passage's distinctive words occur zero times in the result. One leaked boundary — a chunk running 3.79–7.86 across a drop window at 7.41–8.57 — let a dropped restart survive and invalidated a whole intro build; the fixed plan moved the chunk end to 7.35 and passed every word-level check.

## Measure sync per take, never assume it

Multi-camera recordings start their clocks slightly apart, so each camera file runs ahead of the program audio by a fixed offset that differs per camera and per take. Measure the offsets for each take and apply them to the video seeks. Never reuse a previous take's numbers.

**Sync by waveform, not by motion.** Give every camera a reference audio track: the camera's own microphone, recorded on its own track, never summed into the program mix. Then each camera's offset is a waveform cross-correlation against the master track — sample-accurate, and drift is measurable by correlating in windows across the take. Motion-energy matching is the fallback when no reference track exists, and it is an estimate: its correlation peak is broad, and on a wide angle it missed by frames while reporting a clean-looking number. Where the recording software's video sources carry no device audio (true of OBS on macOS), add each camera microphone as its own audio source on its own track inside the program file. Identify identical-named devices from system records (serial number joined to USB port location), not by asking the creator to tap camera bodies they cannot reach.

**Check the master file against itself.** The program file's own sound can lead its own picture by several frames — the audio path is simply faster than the capture-card video path, and the recorder writes both as they arrive. Aligning every camera to the program picture and then laying the program sound under them bakes that error into every cut, no matter how exact the camera alignment is. Measure it on a clap slate (three sharp claps after rolling, before speech, every take): the clap's audio onset against the frame the hands meet. Fix it at the rig with a sync offset on the audio source so recordings are born aligned, guard-pin the value, and re-prove it on every test take. For a take recorded before the fix, delay the audio by the measured offset as literal samples (extract to WAV, prepend exact silent samples, trim exact) — a standard delay filter chain has been measured delivering the wrong shift — and verify the delivered file by correlating its audio against the source.

## Pre-flight: prove the rig on a test take before filming

No filming session starts on trust. The order is fixed:

1. A configuration guard reads the recording setup back from disk and prints GO or NO-GO: one intended microphone in the mix, reference tracks on their proven devices, the sync offset at its pinned value, recorder paths set, no two angles bound to one device.
2. The creator records one short test: claps, then a tour naming each camera while looking into it. Nothing else is asked of them.
3. One pre-flight command returns one verdict over that test: freeze check, audio battery, and the A/V check read from the claps.
4. The test cut — a real eye-line edit, not a mechanical sampler — goes to the creator to hear and see with their own ears and eyes before the real take. Their verdict is a deciding record.
5. GO plus the creator's okay, then film. Any NO-GO stops the line.

**The freeze gate.** Run freeze detection (ffmpeg `freezedetect`) over the program file and every camera file, on the test take before filming and again on the real take at intake. Any frozen stretch of two seconds or more is a NO-GO. A capture session that dies when a device drops off USB delivers one frame and then nothing, while the preview and the other angles look fine — and frame hashes do not prove motion, because a repeated frame's hash still varies with encode noise. The check must also fail on a missing, empty, or undecodable file: a wrong path produces no freeze lines, and reading that as clean is a false pass. After any cable or device is touched, restart the recording software fresh and re-run the whole pre-flight; a stale session looks correct in settings and only shows up in the recording.

## The deterministic gate

No draft is delivered until a scripted check suite passes on the finished file. The suite, at minimum:

- No repeated footage: no two chunks overlap more than half a second of source range.
- Lip sync re-measured on the finished draft, residual at most one frame.
- Angle dwell at most twelve seconds.
- Duration within about a second of the plan.
- Audio levels in range after a single loudness normalization pass (do not stack effects under the normalization).
- Clean full decode, and the freeze gate on every camera angle used: `freezedetect` over each file, any frozen stretch of two seconds or more fails, and a missing or undecodable file fails rather than passing on silence. Frame hashes never count as motion proof.
- Pause flow: sentence joins keep a natural median gap and few joins are very tight.
- No embedded subtitle stream on long-form (captions travel as a sidecar file; burned-in captions are for short-form only, bigger and bolder).
- Transcript containment: the draft's transcript is contained in the planned transcript above a threshold, which catches splices that drop or invent words.
- The audio battery, deterministic half: true peak and a count of samples at digital full scale; integrated loudness and loudness range; the noise floor (a low percentile of block loudness across the whole file, not one lucky quiet moment); mains hum at the line frequency and its harmonics measured against their neighbouring frequencies; the silence inventory (no long dead stretch mid-file) and digital dropouts (near-zero runs where the feed died); DC offset; channel balance and the correlation between channels; spectral bandwidth and sub-bass rumble. A stereo pair fed by one microphone whose channels diverge is flagged: divergent channels mean a second source may be in the mix.
- The audio battery, listening half: measurements cannot hear a doubled voice, so a decision model listens to windows spread across the file and answers defect-specific questions per window — the voice doubled (the same voice twice at the same time, two recordings slightly out of sync), slap-back echo, excess room reverb, hum or buzz, distortion, background noise, dropouts, a second audio source under the voice. A defect over 50% in any window fails the gate; 30–50% flags the window for a human listen before delivery. A borderline first read — any defect between 35% and 70% — is confirmed by two more listens on different encodes, and the median of the reads decides: the model is non-deterministic near a boundary (one clean reference window read 50%, then 59%, on the same defect across two runs, against a deterministic count of exactly zero), while a defect that is really there reads high on every listen. The battery also runs standalone on any file with audio — a raw take, a short, a twenty-second pre-roll test — so a bad feed is caught before the edit exists, not after. A window the model refuses through the whole re-encode ladder is UNSUPPORTED and blocks the gate — a blocked or unrun listen is a hard stop, never a pass with a note, and measurements never substitute for listening.

A failed check sends the draft back for a fix. A draft is never delivered with a warning in place of a pass.

## Layered review, strongest last

Run the reviewers in this order, each on the exact final file:

1. **Deterministic measurements** (the gate above).
2. **A cheap vision model** as a fast screen over sampled stills and the transcript. Advisory only; log its scores.
3. **The editor's own review**: read the finished draft's transcript end to end and watch the draft. This layer owns verifying every model finding against the source files.
4. **The strongest available video model**, watching the finished file in slices, last. Its findings block the draft until resolved. Encode the slices to a fixed quality spec — CRF 20, audio at 128 kbps, about 18 MB per three minutes at 480p. Low-quality slices manufacture findings: a CRF 28 / 64 kbps pass invented a dozen phantom audio defects (echo, crackle, pitch drops) on a clean final, every one disproven when the same file was re-reviewed from an HQ encode. A finding that appears only in a low-quality slice is re-tested on an HQ re-encode before any other verification work.

Two rules govern findings:

- **A strong reviewer's finding is presumed real.** Dismiss it only with positive evidence from the record that decides the question (the actual frames, an audio measurement, the source transcript), never with a plausible explanation. When the strong reviewer's record is better than the editor's judgment, the reviewer stands.
- **The audio is the deciding record for whether a word is present.** Comparing two transcripts against each other can falsely confirm a dropped word; listen to (or transcribe) the actual audio segment.

**Score the finished video with the decision model.** The decision model that screens transcripts also takes real video and audio: send the finished video to `google/gemini-decision-2` on the OpenRouter decisions endpoint as `video_url` state parts carrying `data:video/mp4;base64,...` URLs — no transcript in the state. Slice at about 180 s, 480p, audio kept, and ask the same six questions used for transcript scoring (quality: holds attention, delivers thesis, flows, signup pull — the composite is the mean of the four; defects, lower is better: repeated, repeats topic). Report per-question averages across slices, by model, as percentages. The endpoint's content filter false-positives on base64 substrings; a blocked slice is re-encoded at a heavier or smaller recipe, or split into windows, and resubmitted — same content, different bytes — until every second is scored. One class of file can stay blocked through the whole ladder: studio program files have been refused on three different encodes while review copies of the same material passed. When a file stays blocked, that is a hard stop: the listen is UNSUPPORTED, the gate verdict is BLOCKED, no draft is delivered and no filming is green-lit on measurements alone, and no audio property the measurements cannot prove is ever claimed. Absence of echo is the standing example: loudness, peaks, and noise floor do not measure reverberation, so "no echo" is a claim only a listen can make. The video score is not a luxury: transcript-only scoring read one finished cut's attention at 21% where the video itself scored 62%, and understated both cuts it compared (45% vs 38% as transcripts; 64% vs 55% as video).

## Inserts: manifest, timing, occlusion

Every build that adds B-roll writes a manifest beside the draft: each insert's asset, treatment (fullscreen, card, or corner inset), start and end in draft time, and the transcript anchor it was timed to. The gate consumes the manifest.

- **Transcript timings drift on long takes.** Word timings from transcribing a long draft drift progressively late (measured: about +9 s by the twelve-minute mark). Verify insert timing against the plan transcript with drift correction, or by audio-envelope correlation, never against the draft transcript alone. The correction is mechanical: align the draft transcript against the plan transcript in a ±20 s window around each anchor, take the drift as the median of at least five aligned word deltas, and correct the anchor time by it. The insert passes when its start lands between −0.15 s and +2.5 s of the corrected anchor time.
- **Fullscreen stills must be landscape and high-resolution** (source width at least the render width, aspect at least 1.5). Anything else gets the card treatment: solid background, tight crop, contrasting border. A portrait image pillarboxed into a fullscreen slot is a defect.
- **Overlays never cover the speaker's face or the content being shown.** If a shot has no empty space, fullscreen the insert when it qualifies or drop it. Corner insets stay small, about 15 percent of frame width.
- **Catalog every still** with its dimensions and eligibility (fullscreen, draft-resolution, card-only) before it can enter a build, and check the catalog before searching for a new one. Retired assets are named as retired so they are never reused by accident.

## Short-form derivatives: density carries the cut

Shorts cut from a finished long-form live or die on density. The talking head alone does not hold a short-form viewer, however good the line is: a build whose motion sits in a few of its seconds reads as a static head with captions, and the creator will call it bland.

- **A visual change every two to three seconds.** No stretch longer than three seconds passes without a visual event — an insert, the card, a transition, a caption accent. The build writes an event map (every event, timestamped) into the manifest, and the gate audits it: the longest gap between events is a checked number, not an impression.
- **Never zoom the speaker's face.** Punch-in zooms and scale punches on the face are banned — the creator rejected them on sight. Motion belongs on the inserts: a dolly move, a wipe, or a push on the B-roll itself is fine and expected.
- **Use the motion library's blocks as shipped.** Inventory the animation library before building and compose its registry blocks — the transition families, the caption components — rather than hand-rolling equivalents in raw tween code. A build that ignores the library ships visibly blander motion, and the gap is obvious to the creator.
- **Generated B-roll is a first-class source.** When the catalog lacks a scene, object, or concept a line calls for, generate it: an AI image for a still, an AI video clip for motion. Where the line implies movement — flames, water, a machine running — a moving clip beats a still of the same subject, and a still of inherently moving content reads as static to a reviewer. Real people are never generated: a real person's likeness is a fabrication, so real people stay real photographs from the catalog. Every generated asset enters the catalog with a full entry, marked as generated, with its prompt recorded, in the same pass that first uses it.

## Audio lessons

- **One microphone live, proven before the take.** A recording can sum a second microphone the editor never sees: a global auxiliary channel in the recording software, set to the operating system's default input, fed a capture card carrying a camera's built-in room mic at full volume alongside the real microphone, and every level, sync and pause check passed the result — twice, in two drafts — because none of them listens. The creator heard the doubling both times. The defences are mechanical: in the recording software, disable every global audio channel and keep every capture source's audio out of the mix so only the intended microphone's channel is live in it — camera microphones may still record on their own separate reference tracks for waveform sync, feeding nothing else; set the OS default input to that microphone, so "default" can never mean a capture card; and before filming, record twenty seconds at take levels and run the listening panel on it. A summed second microphone cannot be unmixed from a finished recording; the same defect is a twenty-second catch before the take.
- If the edit concatenates many small audio segments, stream-copying them accumulates encoder priming drift (measured: ~28 ms per segment, ~10 s over a long video). Resample with an async compensator in the mix step.
- The program file's audio track is the master when per-camera files carry no usable audio. Check its peaks before the next take; a hot recording (peaks near 0 dB) should be turned down at the source.
- **Mastering is a separate, approved step with a fixed chain** (two earlier iterations were rejected before this one was approved from an A/B):

  ```
  highpass=f=75:poles=2,
  equalizer=f=280:width_type=q:width=1.1:gain=-2.5,
  equalizer=f=4800:width_type=q:width=1.2:gain=2,
  equalizer=f=9500:width_type=q:width=1.5:gain=1,
  deesser=i=0.35:m=0.5:f=0.5,
  acompressor=threshold=-16dB:ratio=2.2:attack=12:release=220:makeup=2:knee=3
  → float WAV → loudnorm two-pass (measured values) to I=-14, TP=-1, LRA=11
  ```

  Send the creator the mastered full audio plus a 25-second A/B (the original, then the same window mastered) and get the verdict before the chain touches video. Verified output on the first file run through it: −13.95 LUFS integrated, true peak −0.79 dB after the AAC encode.
- **Mastering polishes; it cannot remove room sound or fix a hot recording.** Check the source before rolling: program gain set so peaks land near −7 dB, the recorder's processing state read and recorded, the microphone distance checked. A take whose program track peaked at +3.3 dB still sounded unmastered after the full chain — the defect was in the source, not the chain.
- **Gate the audio against the profile of the chain that produced the file.** The mastered signature (−14 LUFS class) and the single-pass loudness signature are different bands; one fixed band makes the gate contradict the approved chain on every mastered file.

## Deliver with the checklist

Every draft or final delivered to the creator ships with the pipeline's own checklist, in this order. Each line carries its proof — a gate result, a measurement, a score — or an explicit not-done with the stage it belongs to. No line is claimed done without its proof named. An early-stage draft reports the later stages' lines as not done rather than leaving them blank or implying a finished edit; the checklist is how the creator knows what the draft in front of them actually is without auditing it themselves.

1. Cuts match the plan; dropped passages verified absent
2. Ums, ahs, and fillers removed
3. Restarts and false starts removed
4. Pauses natural (pause-flow gate numbers)
5. Lip sync measured for this take and inside tolerance
6. Motion on every camera
7. Audio mastered (chain named, LUFS and true peak measured)
8. B-roll added per the B-roll map, inserts gated
9. Trailer intro / soundbite highlight in place
10. Captions sidecar present and corrected
11. Deterministic gate results, every fail dispositioned with evidence
12. Decision-model score on the exact delivered file (percentages, per question)
13. Editor's own full watch and listen done

## Delivery

Deliver with a checks table: one row per layer (deterministic gate, vision screen, editor review, strong-model watch), each with a status mark. A check that could not run is marked as not run, never shown as passed. State the draft's duration, what changed since the last draft, and which findings were fixed versus cleared with evidence.

Any background job whose result the creator is waiting on — a review, a render, a bake-off, a scoring run, an upload — gets a one-shot timed check set at launch, for its expected completion window; the check reads the actual output and delivers or reports it. A completion handoff alone is not a delivery mechanism, and a finished job nobody reads is a failed gate. Before ending a turn with work outstanding, name the check that catches each open item.
