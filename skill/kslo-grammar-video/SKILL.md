---
name: kslo-grammar-video
description: Produce, revise and share "Kayla's Grammar Lab" grammar explainer videos for HKMA K S Lo College ("K S Lo students") from teacher-supplied grammar-book pages. One 16:9 video per unit title (never unit numbers), presented by VTuber study buddy Kayla (design A 'Neon Pop', Laomedeia voice), with reusable Seedance intro/transition/outro clips, design-led HTML/Chromium motion graphics, K S Lo English logo at start, body and end, English + written Chinese captions and YouTube text. Public assets, engine and topic records live in ksloenglish/kslo-grammar-video. Private review media are indexed, not released. Use to make a new grammar topic, fix script/voice/pronunciation/layout/timing in an existing one, rebuild, cut production cost, publish assets or set up colleagues. Not for vocabulary videos (use kslo-vocab-video).
---

# Kayla's Grammar Lab (grammar video series)

A new topic needs **no video generation**. Reuse Kayla's library clips, sprites, music, SFX, fonts and engine
from the repo. Only the body script, the body voice lines and the scene scripts are new. Read before acting:

| Read | When |
|---|---|
| `references/requirements.md` | Start here for standing rules; a dated, teacher-approved topic exception takes precedence within its scope. |
| [December rebuild handover](references/present_and_past_rebuild_2026-12.md) | Read before any work on *The present and the past*: accepted Editorial Type B prototype, approved shortened script, rejected gait, private visual revision 3, section transitions and protected versions. |
| `references/cost_saving.md` | ALWAYS before planning. Money-saving rules and the quality gates they must keep |
| `references/script_writing.md` | turning grammar pages into the body script; tables/vocab strategies; timing; approval documents |
| `references/engine_and_design.md` | building scenes, timeline, holds, templates, build commands, project file map |
| `proto/DESIGN.md` (in the project) | before writing or changing any scene script. Design system and builder brief |
| `references/voice_and_audio.md` | recording, pronunciation checks, splicing/pauses, final-consonant audibility, mix |
| `references/qa_checklist.md` | before showing stills, after every render, before delivery |
| `references/corrections_log.md` | any reported defect (check whether it happened before) and after every production |
| `references/sharing_and_access.md` | repo, releases, colleague setup, publishing, `gh` terminal gotcha |

## Setup

```bash
sudo pip3 install -q soundfile scipy pyloudnorm praat-parselmouth opencv-python-headless faster-whisper playwright
ls /usr/bin/chromium || python3 -m playwright install chromium   # layer.py uses /usr/bin/chromium, else Playwright's
S=/home/ubuntu/skills/kslo-grammar-video/scripts
bash $S/fetch_assets.sh                     # public clone -> ~/kslo-grammar-video (no login needed)
P=/home/ubuntu/kslo_grammar_<topic>        # ONE folder per video
bash $S/init_project.sh $P                  # engine + assets + reference topic; old absolute paths rewritten
cd $P/render && python3 build.py timeline   # smoke test: reference topic = 319.60 s
```
`init_project.sh` copies the historical October reference topic (`present_and_past`), not the December review video or its chosen editorial treatment. Replace its topic
content as described below and keep `$P/reference/` for consulting. Never edit the asset-repo copy directly.

## Inputs: ask first (blocking)

1. The grammar-book pages (images/PDF). Use them freely: simplify, reorder, elaborate. Not every example is needed.
2. The exact **unit title** (e.g. "The present and the past"). On-screen title = "Kayla's Grammar Lab" + unit title.
   **Never show unit numbers.**
3. Anything unclear: target form level, preferred terms, length limits. Default length is about 4-5 min. Going longer
   is acceptable without a teacher-set limit. For the December rebuild of *The present and the past*, the whole programme must fit within 5:00; trim scope, not reading time.

## Workflow and approval gates

1. **Plan (no generation).** Draft the running order and the word-for-word body script in
   `scripts/single_script.py` (same data shape as the reference) per `script_writing.md`. Outro-card points = the unit's
   **real grammar points only**. Estimate timing with the measured speaking rate.
   For each concept-bearing timeline or similar visual, script Kayla's natural spoken link from the visible event/relationship
   to its meaning, the named grammatical form and the actual example. Plan reveal → explanation → preserved silent reading hold.
   Write a concise topic introduction Kayla can explain in full; the book's opening passage is not a template.
   Script a brief spoken takeaway for each recap sheet. Split a crowded recap into separately held sheets, shown one at a time.
2. **GATE 1: script approval.** `python3 scripts/build_body_doc.py`. Show the body-script document (lines, timings,
   on-screen plan), including the spoken teaching-link audit in `script_writing.md`, in a blocking ask.
   Record the exact script version and approval status; drafts are not approval. Record no voice before approval.
3. **Voice.** `python3 scripts/tts_lines.py` (TTS respellings for recording only, e.g. `K S Low`, `Ching Yee`; add
   new ones to its `RESPELL` list before take 1) → one `generate_speech` call per line with the recorded Kayla
   settings → `prep_voice.py` → `word_times.py`. Blind-check only risky words
   (`voice_and_audio.md`). Name the standalone `-ing` label as three distinct English letters **I–N–G**
   (/aɪ ɛn dʒiː/), using the generator's suffix-label map for TTS only; keep whole words and approved text intact.
   Fix a single word by splicing a short re-take. Never re-record the library lines.
4. **Scenes.** Edit `render/scenes.py` (scene list, voice ids, layouts, SFX). Write `proto/scenes/<SID>.js` per scene
   from DESIGN.md and the reference scenes. Level cards and quiz questions use `_level.js` / `_quiz.js`. Holds go in
   `proto/holds/<SID>.txt` (focus-dimmed review scenes `3.9`; level cards `1.2`). For 5+ new scenes, parallel
   subagent builders may be used with the DESIGN.md brief and strict per-file ownership.
   Plan ongoing-action travel, scale, marker position and available track/duration together around a natural validated
   gait before building; use the ongoing-action rule in `engine_and_design.md` and encoded checks in `qa_checklist.md`.
5. **GATE 2: stills gallery.** Render key moments of EVERY scene (`build.py stills <SID> t ...`). Self-QA them
   (`qa_checklist.md`, incl. `align_audit.py`). Show one batched gallery for teacher review **before the full render**.
   Any new visual direction gets a mockup first.
6. **Render** as background work:
   `cd render && nohup sh -c 'python3 build.py render && STEMS=1 python3 build.py audio && python3 build.py mux' &`
   (about 10-15 min, 6 workers). For revisions, re-render only the changed SIDs (`build.py render <SID> ...`), then
   `audio` + `mux`.
7. **QA and copy.** Run every gate in `qa_checklist.md`: encoded-frame spot checks, two transcriptions +
   `verify_transcript.py`, actual final-audio teaching-link listening with recorded findings, black and silent ending,
   −16 LUFS. Script/still checks do not pass the final listener gate. Delete the cached `build/qa/final_audio_fw_words.json` and re-crop
   `bye.wav` (L3 t0 + 6.13 s) after **every** render, or the checks run on stale audio. Then `captions.py` (EN + written Chinese zh-HK, same
   timings) and `youtube_text.py` (chapters from the final timeline; never mention AI/Manus).
8. **Deliver** the MP4, both SRTs and `output/YouTube_text.md` as file links. Keep `NOTES.md` current throughout:
   decisions, chosen takes, defects/fixes, metrics, versions. It is the failsafe when context is compacted.
9. **Record and publish** after acceptance. Add this production's defects and fixes to
   `references/corrections_log.md`. Keep in-progress records separate from media releases. Publish only with acceptance and publishing authority; then run `scripts/publish_assets.sh`, push, create the release and sync the skill
   copy in the repo (`sharing_and_access.md`).
10. **After any skill edit**, local changes are overwritten by the account's stored copy at the next message. Validate,
    sync `skill/kslo-grammar-video/` in the public repo and the private vault (`kslo-skills-vault`), then deliver
    `SKILL.md` so the owner can choose **Add to My Skills** / universal update.

## Revisions: what to re-run

| Feedback | Fix | Re-run |
|---|---|---|
| On-screen wording, layout, alignment | edit that scene's JS (or scenes.py) | stills → `render <SID>` → `audio` → `mux`; captions only if speech changed |
| More reading time | `proto/holds/<SID>.txt` | `timeline`, render that SID and every later SID (start times shift), `audio`, `mux`, captions, YouTube text |
| Mispronounced or inaudible word | short re-take + splice or tame (`voice_and_audio.md`), update `audio/takes.json` | prep + word times for that line, render that SID, `audio`, `mux`, verification |
| Noise in a pause | silence-seeking `insert_pauses.py` | as above |
| Library clip glitch | `scripts/retime_clip.py` (fixed version) + `clip_qa.py`; Seedance only if unfixable | that clip scene, `audio`, `mux`, republish the clip |
| YouTube copy only | `youtube_text.py` | no render |

Keep the previous MP4 and SRTs as `_vN` before re-rendering. Deliver one labelled changes-overview image of encoded
frames with the links. Publish an accepted revision as the next release tag; never overwrite an earlier release.

## Non-negotiables (most-repeated defects)

- Viewers have not read the book. Label every screen so they know what the bubbles, chips and lists are about.
- After a teaching visual presents a concept, have Kayla say what the depicted event/relationship means and why the
  named form fits the actual example. On contrasts name both relevant forms: 'bell rang' as a completed event in the
  simple past; 'was walking' as an action in progress in the past continuous. Labels, LONG/SHORT coding and longer holds
  cannot supply the spoken explanation. Avoid duration/connector shortcuts, duplicate wording, decorative-art or physical-axis
  narration and extra text panels; retain required recap takeaways and silent reading holds (`script_writing.md`).
- Highlight only the intended words. Align related lines by visible ink edge. Centre text vertically in pills.
  Leave breathing space round icons and labels. Use solid quiz blank lines, never underscores. Kayla and the header
  never cover content.
- Give at least 1.5 s of reading time after each list or tip. Rushed screens were the most frequent complaint.
- Fade to complete black with silence at the end. Show the logo at start, body (header logo height = divider) and end,
  never with glow or backing.
- Make focal signals solid (`qToken()` '?', mint tick disc), icons literal MIT `badge()`s, compound chips docked with no
  gap, single glyphs ink-centred (`inkGlyph()`), and enlarge lone examples into empty space.
- Keep a complete example on one line when it fits at a comfortable normal reading size. Use the available safe width
  and reflow competing content before wrapping; never shrink type to force a fit. Verify any necessary meaning-boundary
  wrap by native-render width (`engine_and_design.md`).
- Put a remark introducing the main example in a subtle, content-width, fully rounded capsule with dark legible text,
  inset padding and clear space before the unboxed sentence. Do not apply this decoration to unrelated elements.
- Calibrate comparable first-body-content layouts to the padding ABOVE 'Simple past · Finished' in private v9
  (2.12008 s), explicitly including 'Today · In progress now' (9.518316 s), per Ken's 10 December 2026, 03:05 HKT rule.
  At 1920×1080 the header ends at row y105, paper starts y106 and the heading first appears y147: **41 clear rows**.
  Measure to the physical visible top of the first foreground heading (including highlight extents), or the first
  context pill's exterior when the title sits in the mast; scale proportionally at other resolutions. Do not substitute
  font-box padding, capsule inset padding or capsule-to-example spacing. Keep unrelated hero/title and ruled
  compositions separate. Preserve the lower heading gap, independent v6 capsule gap, v5 timeline clearances and readable
  type; do not transfer crowding downward. See [L19](references/requirements.md#layout-clarity-and-reading-time) and the
  visible-row measurement in `engine_and_design.md` / `qa_checklist.md`. The 21:39:48 HKT upper-gap correction remains;
  the superseded 21:20 heading-to-lower-divider interpretation must not return.
- Highlight or underline only inflectional suffixes directly taught in the current grammar point. Keep the plural
  '-s' in 'Two actions at the same time' plain; mark 'plays', 'walked' or 'walking' only where their suffix is taught.
  Keep headings, labels, incidental examples and quiz instructions plain by default. A future noun-plural lesson may
  emphasise its taught plural suffixes. This supersedes the earlier blanket all-suffix rule (21:50:33 HKT, 9 December).
- Retain a pedagogically relevant primary whole-verb/phrase underline; use a contrasting fill highlight for its taught
  nested inflectional suffix, never a second underline. Keep independent taught suffix marks without a parent underline;
  remove incidental suffix emphasis under the current teaching-point rule (`engine_and_design.md`, `qa_checklist.md`).
- Give each timeline its own band. Measure clearance from all visible labels, notes and brackets, not the axis;
  target roughly ≥48 px between bands and ≥64 px to the frame bottom at 1080p where practical, including entrance poses
  (`engine_and_design.md`, `qa_checklist.md`).
- Treat aesthetics as an acceptance criterion, not merely absence of overlap. Preserve a full clear band from the
  preceding sentence's last ink/underline to the timeline's highest actual figure/mark without sacrificing lower gaps.
  In paired comparisons, use matching 'Now' case, weight and size on one inset anchor guide; leave an evident horizontal
  gap from earlier time labels. Choose spacing for the composition, not universal coordinates (`engine_and_design.md`).
- For this lesson and comparable future series timelines, draw the coloured continuous-action interval as an arrowless
  continuous strip with the same plain round cap at BOTH ends. The separate thin neutral chronological axis may retain
  its directional arrow, as in Ken's chosen example. Leave grammar-transfer arrows and event markers unchanged; do not
  apply this convention to every arrow in unrelated videos (`engine_and_design.md`; 9 December 2026, 21:48 HKT).
- Review actual character anatomy and gait: coherent neck/limbs, credible foot contact and knee/pedal cycles. Inspect
  the encoded motion at normal speed and enlarged; pixel movement alone never certifies believable movement
  (`qa_checklist.md`).
- Keep comparable ongoing actions at consistent natural speed and cadence across a mid-action event. Never ease out
  after a bell, to fill narration or to fit the screen. Plan geometry and duration together while preserving cue and
  visibility; reserve genuine deceleration for a semantic stop, such as school arrival (`engine_and_design.md`).
  Check both event sides, the reported time and the action's end in actual encoded 1× playback, normal-size and enlarged.
- Apply Ken's **10 December 2026, 07:20:28 HKT** pronunciation rule to every new or explicitly revised Kayla grammar
  video: when naming `-ing`, say **I–N–G** (/aɪ ɛn dʒiː/), never one-syllable /ɪŋ/. Speak actual words such as
  'walking' normally. Keep canonical `-ing` on screen/in captions and the shared sentence unchanged. Do not extend
  this to `-ed`, rewrite old records or alter older publications. Listen for all three letters in the final mix;
  the earlier one-syllable v17 treatment is superseded (`voice_and_audio.md`, `qa_checklist.md`, December handover).
- Encode Chromium/HTML motion frames from **lossless sRGB PNGs** with explicit full-range RGB → limited-range BT.709
  conversion and BT.709 VUI tags (`engine_and_design.md`, `qa_checklist.md`). Never pipe full-range BT.601 Chromium
  JPEGs into FFmpeg with bare BT.709 tags, which shifts Kayla's hair and UI colours across scene joins (v25 fix).
- **Fresh-start HyperFrames option (13 Dec 2026):** when starting a topic from scratch or unifying intro, body and
  outro in one motion system, HeyGen's open-source **HyperFrames** (HTML/CSS/JS deterministic renderer) may be used
  while reusing Kayla's approved assets (Design A sprites, Laomedeia voice, transparent K S Lo logo, fonts, music/SFX,
  licensed icons) and every standing pedagogy, pronunciation and QA gate.
- Use no Unicode symbols missing from the fonts (glyph check). Use British spelling and single quotes.
- ASR and automated video analysis do not prove pronunciation or layout. Look at full-resolution frames and listen in
  context.

## Scripts

| Location | Purpose |
|---|---|
| skill `scripts/fetch_assets.sh`, `scripts/init_project.sh` | public clone; new project folder with path rewrite |
| `render/build.py` | `timeline`, `stills SID t…` (→ `build/stills/`), `sheet [SID…]` (3-frame contact sheets), `render [SID…]`, `audio` (`STEMS=1` for stems), `mux` |
| `proto/layer.py`, `lib.js`, `shell.html`, `scenes/`, `holds/` | design-led scene layer rendered in headless Chromium |
| `scripts/single_script.py`, `build_body_doc.py`, `build_proposal.py` | script data (single source of truth) and approval documents |
| `scripts/tts_lines.py`, `prep_voice.py`, `word_times.py`, `insert_pauses.py`, `dcheck.py` | voice lines, prep, word timings, pauses, final-consonant audibility |
| `scripts/captions.py`, `youtube_text.py`, `verify_transcript.py`, `align_audit.py` | captions, copy, transcript and alignment verification |
| `scripts/make_avatar.py`, `make_sfx.py`, `retime_clip.py`, `clip_qa.py` | sprites, SFX, library clip retime and QA (rarely needed) |
| `scripts/publish_assets.sh` | stage the public repo from a finished project |
