# The source base

```mermaid
flowchart LR
  A["Source"] --> B["What it contributes"]
  B --> C["What the skill takes"]
  C --> D["Where it is weak"]
```

What each source contributes to this skill, what the skill takes from it, and where each source is weak. A run cites a source at the strength it carries here, never stronger.

## The method's own production practice (internal evidence)

**The production record behind this skill (2026).** The measurements stated in the skill come from cutting one 30-minute, four-camera talking-head take through ten drafts, with every draft gated and reviewed before delivery. The numbers, each measured on the finished files it describes: per-camera sync offsets of 1 to 18 frames, differing by camera and by take, with the camera files running ahead of the program audio; a sentence-join pause distribution whose crushing (median near 0.22 s) produced speech listeners heard as chopped, against the ~0.34 s median the gate now holds; transcript word-timing drift on long drafts, +2.0 s at 2:20 in and +8.8 to 9.0 s from 12:30 on; encoder priming accumulation under stream-copy concatenation of roughly 28 ms per segment, about 10 s across a long video; a speaker introduction spliced into a later passage by an over-tight stage 2, flagged by the reviewing model in two consecutive drafts and wrongly cleared by transcript comparison before the source proved it real — the origin of both finding rules; and insert failures (late cards, a portrait still pillarboxed into a fullscreen slot, a soft frame passed at small size) that became the manifest, the aspect and resolution checks, and the full-size audit. **Strength:** every claim traces to a measurement on a real draft, and the failures are kept in the record rather than edited out. **Limits:** one production, one speaker, one toolchain. The thresholds are starting bars to re-measure on a new setup, not constants of nature, and the skill says so where it states them.

## Tooling

**FFmpeg.** https://ffmpeg.org/documentation.html — The measurement and rendering substrate of the pipeline: full decode checks, loudness normalization in a single pass (loudnorm), resampling with async compensation in the mix step, per-chunk input seeking so a fix re-renders one chunk instead of the whole draft, and frame extraction for sync measurement and review stills. **Taken:** the gate's decode and levels checks, and the priming-drift fix, are FFmpeg operations, named so any pipeline can reproduce them with the tool it already has. **Weak:** FFmpeg measures only what it is told to measure; the bars it checks against come from the internal evidence above, not from the tool.

**Whisper (OpenAI) and faster-whisper.** https://github.com/openai/whisper · https://github.com/SYSTRAN/faster-whisper — Transcription and word timings: the plan transcript the cut is built from, the draft transcript the containment check compares against, and the text the editor reads end to end in the review layer. **Taken:** transcripts are evidence, not truth. The deciding-record rule (the audio, never a second transcript, settles whether a word is present) and the drift lesson (insert timing is verified against the plan transcript with drift correction, never against the draft transcript alone) both come from watching Whisper-derived transcripts disagree with the audio and with each other on real drafts. **Weak:** word timings on long audio drift progressively late (measured above), and names and coined terms garble; a transcript alone never times an insert and never clears a dropped word.
