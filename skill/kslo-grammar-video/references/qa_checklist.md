# QA checklist: Kayla's Grammar Lab

Run all applicable gates from the project root (`$P`) or the stated directory. **PASS means the actual final encoded MP4 and its current source assets meet the criterion**; a previous version, a code inspection or an unverified model claim is not PASS. Fix, rebuild downstream assets and re-run affected gates after every change.

## 1. Pre-render content and asset gate

For the December rebuild, apply the [topic-specific checks](present_and_past_rebuild_2026-12.md) at script, still and final gates: ≤5:00 end to end; exactly five recorded questions in teaching order; no disallowed form anywhere, including intermediate frames. Compare each selected transition against its accepted version; check rights before any external use. Record these as pending until verified on the actual programme.

- [ ] **Approved source and title:** teacher has approved the body script, source-page changes, title-only naming, sentence wording and quiz key.
- [ ] **Opening comprehension:** compare the first topic-specific screen with Kayla's line. Remove any background passage students would have to read on their own. Kayla explains the example and its grammar point without requiring prior book knowledge.
- [ ] **Spoken, screenshot-ready recap:** check each complete sheet at viewing size and listen to it without looking. Kayla briefly restates its main point; the narration is not just a screenshot instruction. If text is dense, split by meaning and verify each sheet's stable reading hold in the final video.
- [ ] **Script teaching-link audit:** for every concept-bearing timeline or similar explanatory visual, the exact line states the depicted event/relationship's meaning, why the named grammatical form fits and its link to the actual example. Contrasts name both relevant forms. Check meaning/viewpoint rather than 'short = simple / long = continuous' or connector-only tense rules. Plan reveal, explanation and a preserved separate silent reading hold. Record script file/hash or version, SIDs, findings, justified decorative/repeated-visual exclusions and teacher approval time/status. Drafts and the two private v11 annotations are not script approval or recorded speech.
- [ ] **Real grammar recaps:** level labels, header chips, quiz grammar tags, cheat sheet, outro chips and chapters name source grammar points, never teaching devices.
- [ ] **Avatar/library integrity:** use supplied Kayla sprites and generic retimed intro/transition/outro. Check the library clip's pronunciation, gesture timing, neutral endpoints and no slow/stretched tail if it changed.
- [ ] **TTS take audit:** every take has a falling statement tone, clear phrase/function words, natural delivery, no extra sound and measured/risk-listened pronunciation. Do not use ASR as proof of accent/stress/final consonants.
- [ ] **-ing label text-map PASS (10 December 2026, 07:20:28 HKT):** every explicit standalone `-ing` label uses the TTS-only `I, N, G` map, targeting three distinct English letter names /aɪ ɛn dʒiː/. Run `scripts/test_tts_pronunciation.py` from the updated reusable engine/project; confirm common labels, unchanged whole words, `-ed`, other respellings and `approved` line data. Keep canonical `-ing` on screen/in both captions and the approved shared sentence intact. Remove live one-syllable `ing` fallbacks; preserve historical records/publications. This text test is separate from final listening below.
- [ ] **Glyph coverage:** no unsupported Unicode arrow/tick/cross/circled-number glyph is left in lesson text. The renderer's `gl.check_glyphs()` must run on every string; use SVG/drawn primitives instead.

## 2. Scene/build gate

```bash
cd "$P/render"
python3 build.py timeline
python3 build.py stills H 0.2 3 8
python3 build.py stills 2.2 3 15 27.5
python3 build.py stills Q4 0.3 3.0 5.2
python3 build.py sheet H 1.2 2.2 Q1 Q4 C
```

- [ ] **Full-resolution still review:** for every changed scene, inspect 1920×1080 stills at its entrance, busiest state, review hold and 0.2 s before exit. Do not rely only on 640×360 sheets.
- [ ] **Layout PASS:** no crop/overflow; visible-ink left edges line up; at least 16 px between neighbouring elements; text clears panel edges, header and Kayla; text is at least 20 px; no unexpected empty state; final lesson graphic exits cleanly.
- [ ] **Sentence-width PASS:** measure the complete example in its actual loaded font at native render width. Use available safe space and reflow competing art before wrapping; keep comfortable normal type size. Record no-wrap width, available width and final line count. Any necessary wrap is at a meaning boundary, with suffixes/verb phrases/punctuation intact. Inspect reveal states and the encoded finished hold.
- [ ] **Introductory-remark PASS:** a remark introducing the example uses a subtly tinted content-width capsule, fully rounded ends, dark legible text and inset padding. It clears the example's ink. The example stays unboxed and unrelated labels are not decorated.
- [ ] **First-body-content optical-gap PASS (L19; guide approved 10 December 2026, 03:05 HKT):** calibrate comparable layouts to private v9 'Simple past · Finished' at 2.12008 s, explicitly including 'Today · In progress now' at 9.518316 s. Reference: header last row y105, paper first row y106, heading first visible row y147; y106–y146 gives **41 clear rows**, not the 42-row occupied-endpoint index difference. Record `first_foreground_top_y − first_paper_row_y` and compare with `41 × frame_height / 1080`, including raster rounding. Use the first heading's physical visible top, including suffix/highlight extents, or the first context pill's full exterior top when the title sits in the mast. Check that the intervening band is clear across the occupied span. Do not use font boxes, capsule insets or capsule-to-example spacing. Exclude unrelated hero/title and ruled compositions. Record baseline/revised bounds and gaps independently of the contextual-example gap; preserve lower heading gaps, all v5 clearances, safe zones and readable type. See `engine_and_design.md` for the row convention.
- [ ] **Contextual-label-to-example optical-gap PASS (where comparable):** separately record `example_top_visible_ink_y − contextual_capsule_bottom_visible_y`, using the complete visible capsule and example ink/highlight. Record baseline/revised bounds and pixel gaps; increase clear space while retaining the rounded tinted label and unboxed example. This independent gap retains no universal pixel target; L19's 41-row guide applies above first body content only. For both optical-gap gates inspect the current encoded entrance/reveal/busiest/hold/exit states at native and final viewing size; record minimum gaps, controlling elements, timestamps/frame indices and file/hash. Keep media gates pending until verified. Documentation-only validation and sync do not wait for media QA or claim programme acceptance.
- [ ] **Suffix-scope PASS (21:50:33 HKT correction):** every suffix highlight/underline maps to the grammar point directly taught on that screen. The plural '-s' in 'Two actions at the same time' is plain. Mark 'plays', 'walked' and 'walking' only where their endings are directly taught. Headings, labels, incidental examples and quiz instructions are plain by default. Do not blanket-exclude noun plural morphology in a future lesson actually teaching noun plurals. Inspect all current encoded reveal/hold states and record the exact marked characters, teaching point, file/hash and frames; keep media QA pending until performed. The earlier blanket all-suffix instruction is superseded.
- [ ] **Nested-emphasis PASS:** a pedagogically relevant primary whole-verb/phrase underline remains. Its directly taught nested suffix uses a contrasting fill highlight, with no second underline; only suffix letters are highlighted. Independent taught suffix marks without a parent underline may remain; incidental marks are removed under the suffix-scope gate. Inspect first-visible/reveal/hold states in the current encoded file for contrast, attached morphology and preserved wording.
- [ ] **Timeline-band PASS:** measure the complete visible bounds of each band, including labels, notes, brackets and relevant art, not just the axis/container. At 1080p target roughly ≥48 px between bands and ≥64 px from the lowest visible timeline content to the frame bottom where practical. Check in-between entrance poses as well as busiest/hold/exit states. Record minimum gaps, controlling elements, timestamps/frame indices, encoded file/hash and any justified exception; apply stricter safe zones too. Use `engine_and_design.md` for measurement. Keep this gate pending until the current encoded result is inspected at full resolution and final viewing size.
- [ ] **Full upper-band PASS:** across the timeline's entire occupied width, inspect the continuous clear band between the preceding sentence's last ink (including underline/highlight) and the highest actual figure/mark. Record their visible bounds and minimum gap, including the figure's highest moving pose. No figure, label or stroke intrudes elsewhere in the band. Recheck below the last ink, between bands and to the frame bottom; gaining upper space must not sacrifice those gaps or safe zones.
- [ ] **Paired Now PASS (where applicable):** both labels read 'Now' in matching font, case, weight and size, with identical label-to-tick offsets on one shared inset marker guide. Record right-edge inset and nearest visible-edge gap from the earlier event/time-label group to Now. The horizontal gap must be evident at viewing size, not merely positive. For the current comparison, move both Now anchors left together before separating '8:00 yesterday' further; do not impose these coordinates on unrelated scenes.
- [ ] **Continuous-action strip PASS (this lesson and comparable future series timelines; approved 21:48 HKT):** the coloured action interval is one arrowless continuous strip with the same plain round cap at BOTH ends. Neither coloured endpoint has an arrowhead or pointed/chevron tip, including during reveal. The separate thin neutral chronological axis may retain its directional arrow as in the chosen example. Grammar-transfer arrows and event markers remain unchanged. Retain all v7 heading/timeline rules and the independent v6 capsule correction. Inspect the current encoded entrance/reveal/hold/exit at native and final viewing size; record endpoint findings, file/hash and frames. Keep this media gate pending until performed; documentation sync completes separately and does not await media QA or authorise changes to unrelated videos or old accepted/releases.
- [ ] **Aesthetics PASS:** inspect the complete current encoded composition at native resolution and final viewing size. Hierarchy, horizontal/vertical balance, shared guides and breathing space look deliberate and polished. No crowded top band, right-heavy anchors or lost lower clearance remains. Numerical collision checks alone do not pass this gate; keep it pending until optical review is recorded.
- [ ] **Pedagogy PASS:** every book excerpt/diagram/chip group has enough context; intended words only are highlighted; label and colour meanings agree; final readable material receives its required hold.
- [ ] **Teaching cue/hold PASS:** on the current encoded result, the concept is revealed before its explanatory link, and the relevant event/relationship and example remain visible while Kayla explains them. A stable silent reading hold follows; sound bed may continue. Record reveal time, explanation interval, hold start/end, SID and encoded file/hash. Retain required reading time, focus restoration and safe pauses. A longer hold, label or extra panel does not repair omitted speech. Avoid duplicate explanations, decorative-art or physical-axis narration; retain each recap's required takeaway.
- [ ] **Quiz PASS:** blank is one continuous solid line; answer baseline/pill are optically centred; countdown digits are ink-centred and clear of question text; tags neither duplicate nor wrap/crop.
- [ ] **Design-led page PASS:** no browser page or console errors. `layer.py` must fail on an `init/seek`/font readiness error; do not ignore warnings.

### Alignment audit

```bash
cd "$P"
python3 scripts/align_audit.py
# Investigate every 1–14 px near-miss reported; rerun selected scenes if needed.
```

- [ ] **Alignment PASS:** every flagged near-miss is either corrected or visibly intentional; do not dismiss text-vs-shape offsets without full-resolution review.

### Segment smoothness/contact sheets

```bash
cd "$P/render"
python3 build.py render 2.2 Q4
SEG=$(find build/seg -maxdepth 1 -name '*_2.2.mp4' -print -quit)
ffmpeg -y -v error -i "$SEG" \
  -vf "fps=2,scale=480:-1,tile=5x5:padding=8" -frames:v 1 build/stills/2.2_motion_sheet.jpg
```

- [ ] **Motion PASS:** entrances/reveals occur on the intended cue; no CSS-frame flicker, fallback font, motion jump, surprise overlap or unreadable rapid exit.
- [ ] **Focus-dimming PASS:** earlier rows dim only after the next begins; all return to full brightness at review; dimmed scenes have `voice_end + 3.9 s` duration (2.5 s clear review after restore).

### Character anatomy, gait and pedalling

Apply this gate whenever an illustrated body, walker or cyclist is introduced or changed. A contact sheet supplements
motion review; it cannot replace playback. Review the current encoded segment at 1× speed at final display size,
then an enlarged crop at the same 1× speed. Include at least one complete action cycle and entry/exit or stop states.
Use slow/frame-by-frame inspection only to diagnose a defect found in context.

- [ ] **Body PASS:** neck joins head/torso coherently; shoulders, hips and limbs stay connected with consistent proportions. No detached joint, impossible bend, limb swap or silhouette collapse appears during the cycle.
- [ ] **Walking PASS:** forward travel agrees with the gait. The planted foot has credible ground contact without skating; the swing foot clears the ground and lands ahead appropriately. Weight transfer, knee bend and arm opposition read as a plausible walk, including the stop beside the destination.
- [ ] **Cycling PASS:** feet remain on the pedals; crank rotation, knees and leg extension agree throughout a complete revolution. Knees bend plausibly toward the front rather than folding toward the rear wheel. Hands/body stay credibly attached to the bicycle.
- [ ] **Ongoing-action planning PASS (V8):** record travel distance, screen scale, marker location, safe track and available duration as one plan around a natural validated gait. Keep consistent speed/cadence across mid-action events while preserving the cue, full-pose visibility and existing clearances. Reject ease-out used to fill narration or fit the screen. Identify any genuine semantic stop separately, such as school arrival, with a planned deceleration and supported final foot placement. Use `engine_and_design.md` for the construction rule.
- [ ] **Ongoing-action encoded PASS:** watch continuous context on both sides of the event, around the teacher-reported time and through the end of the visible ongoing action. Include complete gait cycles before and after the cue and the late tail; inspect any semantic arrival/stop too. Use the actual current encoded MP4 at 1× normal speed, first at normal display size, then enlarged at the same 1× speed. Check for unnatural slowing, reduced cadence, skating, false stopping, lost cue or loss of visibility. For the v12 report, the review anchor is **30.515524 s**, after the bell during an ongoing walk; the media owner's replacement QA must cover that context and its corresponding current-version time if timings shift. A still, isolated event frame, source preview or slowed playback cannot pass this gate.
- [ ] **Ongoing-action diagnostic evidence:** compare forward displacement/velocity over equal-duration windows before the event, after it and near the action's end. Record cadence or cycle intervals and planted-foot ground support/slip across stance phases in those windows. Record methods, coordinates/scale, units, time ranges, frame indices, justified gait-based tolerances and findings alongside the encoded file/hash and both 1× playback reviews. Quantitative velocity/cadence and planted-foot support checks are supporting evidence, not sole proof of natural motion. Keep PASS pending until actual encoded playback shows a believable action and a semantic stop only where intended.
- [ ] **Evidence PASS:** record the encoded file/hash, reviewed time range/cycle and final-size/enlarged 1× findings. Pixel differences, frame counts, optical flow, timing or stationary poses never certify believable character motion. Keep the gate pending until actual body/action review passes.

## 3. Retimed-library clip gate (only if clip/assets changed)

```bash
cd "$P"
python3 scripts/clip_qa.py intro 12
python3 scripts/clip_qa.py transition 12
python3 scripts/clip_qa.py outro 12
# Make a dense manual motion sheet around any gesture or suspected repeat/freeze.
ffmpeg -y -v error -i clips/retimed/intro_v2.mp4 \
  -vf "fps=8,scale=320:-1,tile=8x6:padding=4" -frames:v 1 build/stills/intro_motion.jpg
# Check for duplicate/frozen frames; compare decoded and mpdecimate counts.
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of default=nw=1 clips/retimed/intro_v2.mp4
ffmpeg -v warning -i clips/retimed/intro_v2.mp4 -vf mpdecimate -an -f null -
```

- [ ] **Clip PASS:** green keys cleanly; framing is stable; no arm snap/size jump; gesture occurs only on its words; clean voice is uncut and lip timing plausible; no slow-motion tail or unintentional repeated/frozen frames. Check intro/outro phrase positions with a gesture contact sheet.

## 4. Full render, encode and frame-spot gate

```bash
cd "$P/render"
python3 build.py render
STEMS=1 python3 build.py audio
python3 build.py mux

# Pull encoded-video frames, including beginning/body/quiz/outro/end.
mkdir -p "$P/build/qa/encoded_frames"
ffmpeg -y -v error -ss 00:00:00 -i "$P/output/Kayla_Grammar_Lab_The_present_and_the_past.mp4" \
  -vf "fps=1/5,scale=960:-1" "$P/build/qa/encoded_frames/frame_%03d.jpg"
```

- [ ] **Encode PASS:** final is 1920×1080, 30 fps and has the intended AAC soundtrack; segment joins have no visual/aural discontinuity.
- [ ] **Encoded-frame PASS:** inspect frames from the actual MP4 at opening, every scene type, all text-heavy holds, every quiz countdown/answer, outro and fade. No clipping, wrong font, chroma edge, logo backing/glow, avatar/text overlap or missing/cropped label is visible.

## 5. Audio, transcript and captions gate

```bash
cd "$P"
# Extract current final audio, make an independent final-audio transcription, then captions.
mkdir -p build/qa
ffmpeg -y -v error -i output/Kayla_Grammar_Lab_The_present_and_the_past.mp4 \
  -vn -ac 1 -ar 16000 build/qa/final_audio.wav
rm -f build/qa/final_audio_fw_words.json      # CACHED transcript B: delete after EVERY render or B is stale
manus-speech-to-text build/qa/final_audio.wav
# Outro clip captions need their own ASR crop starting at L3 t0 + 6.13 s (captions.py reads bye_transcription_*.json)
OFF=$(python3 -c "import json;print([d for d in json.load(open('build/timeline.json')) if d['sid']=='L3'][0]['t0']+6.13)")
ffmpeg -y -v error -ss $OFF -i build/qa/final_audio.wav -t 3.6 build/qa/bye.wav && manus-speech-to-text build/qa/bye.wav
python3 scripts/captions.py
python3 scripts/verify_transcript.py

# Final programme loudness/peak inspection (the build log must also report −16 LUFS).
ffmpeg -v info -i build/mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -45
```

- [ ] **Two-transcription PASS:** `verify_transcript.py` reports **ALL CHECKS PASSED**: final ASR A vs approved script, independent local `faster-whisper small.en` B for word windows/pauses, A/B agreement and B/script agreement. Investigate every low scene/cue rather than normalising a spoken error away.
- [ ] **Pause PASS:** no transcript word appears within each inserted-pause window; listen to the actual mixed audio for tail/noise.
- [ ] **Caption PASS:** English and `zh-HK` cue counts equal the approved caption data; timings are identical, increasing and non-overlapping; English cue text equals approved script; every cue lies within its scene. Chinese is Traditional standard written Hong Kong Chinese and retains English example sentences in English.
- [ ] **Audio PASS:** final mix is **−16 LUFS**; limiter peak is no more than 0.89 (about −1 dBFS); voice is intelligible over bed/SFX. Check selected final consonants over the *mixed* bed, using freshly created `build/stem_*.wav` from `STEMS=1`, where relevant.
- [ ] **-ing label listener PASS:** at normal speed in the actual current final encoded mix, hear three distinct English letter names I–N–G /aɪ ɛn dʒiː/ whenever Kayla names the `-ing` label; reject one-syllable /ɪŋ/, missing/fused letters, added sounds, clicks and unnatural joins. Whole words such as 'walking' remain normal; `-ed` treatment and approved wording are unchanged. Record file/hash, line/SID, range, listener/method, date and findings. Neither ASR nor the text-map test proves this PASS. The earlier v17 one-syllable treatment is superseded; documentation-only sync leaves listening pending and does not alter older media/publications.
- [ ] **Final-audio teaching-link listener PASS:** listen at normal speed to the actual final encoded soundtrack for every audited concept-bearing visual, first without looking, then with its picture. The listener can state the event/relationship, named form and reason using the actual example; speech is natural and intelligible over the bed. For a bell/walking contrast, the listener hears 'bell rang' as a completed event in the simple past and 'was walking' as an action in progress in the past continuous, linked at the depicted moment. Record final MP4/audio file/hash, time ranges/SIDs, listener identity or method, audio-only findings, picture/cue/hold findings, date and PASS/fail/pending. Do not infer this PASS from the script, ASR, labels, an earlier take or automated video claims. Report missing listening as pending and recheck after any relevant audio/timing change.

## 6. Final black-and-silent end gate

```bash
cd "$P"
ffmpeg -y -v error -sseof -0.5 -i output/Kayla_Grammar_Lab_The_present_and_the_past.mp4 \
  -frames:v 1 build/qa/end_frame.png
ffmpeg -v info -sseof -0.7 -i output/Kayla_Grammar_Lab_The_present_and_the_past.mp4 \
  -vn -af astats=metadata=1:reset=0 -f null - 2>&1 | tail -35
```

- [ ] **End PASS:** visually inspect `end_frame.png`: every pixel is black. `astats` reports silence/no non-zero programme tail over the final black hold. Confirm by listening through EOF. The music must not resume or leave a fade tail.

## 7. Delivery gate

- [ ] Final MP4, `.en.srt`, `.zh-HK.srt` and `YouTube_text.md` are current and correspond to the final timeline.
- [ ] YouTube title/description use the actual title, final chapter times, real grammar-point list, caption notice and appropriate tags. They do not mention AI, Manus or generation.
- [ ] Record the exact render/version, changed SIDs, QA evidence and unresolved caveats in `NOTES.md` before context is compacted or the project is handed over.
- [ ] Keep script approval, recording status, actual final-audio listener QA, teacher programme acceptance and publishing authority as separate recorded states. The 10 December 2026, 03:42 HKT v11 gap annotations at 3.759521 s and 22.147291 s authorise no draft recording or acceptance. A documentation-only skill sync leaves all media checks pending until performed by the media owner.

## Known benign log lines and revision evidence (added round 13)
- Three `Broken pipe` / `Error muxing a packet` lines after the clip scenes are the library-clip decoder being closed
  once enough frames are read; they appear in every accepted render. Any other error or Traceback fails the build.
- After a revision render, compare SRTs with `_vN`: only the ASR-timed clip cues may move (≤ 50 ms). Check the
  changed animation in the **encoded** MP4 (e.g. a 0.1 s crop strip of a token hand-over), not only stills.
- Give the teacher one labelled overview image (one encoded frame per requested change, numbered as in the request)
  with the MP4 and SRT links.

## Glyph-centring and focal-signal checks (added round 13)
- Countdown digits and any single glyph in a disc: measure ink box and centre of mass in the rendered PNG; box/mass
  within ±4 px horizontally of the disc centre, vertical ≤ 1 px.
- A key signal (question mark, tick, warning) must be a solid badge/token readable at a glance in a 960 px thumbnail.
- Adjoining formula chips: zero visible gap at full resolution.
- Every icon checked at full resolution for broken paths; prefer MIT catalogue badges.

## Colour-matrix and cross-join palette continuity gate (added 10 Dec 2026)
- [ ] **BT.709 lossless pipeline PASS:** verify HTML/Chromium frames are captured as lossless sRGB PNGs (never raw
  BT.601 JPEGs) and explicitly converted to limited-range BT.709 (`ffprobe` shows `color_space=bt709`,
  `color_primaries=bt709`, `color_transfer=bt709`, `color_range=tv`).
- [ ] **Cross-join colour continuity PASS:** extract encoded frames immediately before and after every scene join
  where Kayla or recurring UI swatches appear; verify hair, skin and brand palette match visually and numerically
  (no warm/cool jump like the v24 BT.601 defect fixed in v25).
