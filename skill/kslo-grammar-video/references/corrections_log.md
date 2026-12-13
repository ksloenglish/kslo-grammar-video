# Corrections log: *The present and the past*

This is the chronological failsafe record. Apply the prevention rule to future topics; do not reintroduce an old defect because a source file still contains a pre-fix prototype or comparison branch.

## Before build — 19 Oct 2026, 22:11–23:30 HKT

| Issue / finding | Root cause | Fix and prevention rule |
|---|---|---|
| Early voice auditions misheard 'K S Lo' as 'ESL students', 'Chaos Slow students' or 'K Law'. | Phonetic spelling and ASR were treated as sufficient. | Choose Laomedeia (Voice 2) at natural pitch; write `K S Low` only in TTS text and use blind IPA listening for every library line. ASR spelling cannot prove 'low'. |
| Kayla's initial transparent avatar base had hair touching the left/right edges. | The original crop had insufficient side margin. | Use the supplied keyed/cropped sprite set and inspect cut-out bounds before a new avatar asset; regenerate with margin before substituting base art. |
| A facecam/minimised avatar risked making Kayla too small or covering teaching. | Layout was not designed around a cut-out. | Use adaptive `std`/`small`/`large` cut-out layouts and keep text out of her safe area. |
| Header logo size was arbitrary. | The header had no measurable relationship between logo and divider. | Make the white logo exactly divider height (reference 58 px, y=30–88); never add a logo glow/plate/backing. |
| Earlier proposal had four episodes, unit/S2/episode labels and a strict five-minute expectation. | Planning followed a generic short-video template. | Supersede with one title-only, future-proof video per grammar unit; aim 4–5 minutes but do not rush. |
| Outro chips read 'Tense Map · Give me five · No -ing Zone · Tenses in stories'. | Teaching-device labels were copied as if they were source grammar headings. | Use real grammar points on all recap surfaces (outro, summary, level/header chips, quiz tags, chapters). Devices remain inside the lesson only. |
| Fredoka/Nunito rendered `→`, `↔`, `✓`, `✗`, `①②③` as boxes. | Unsupported glyphs were inserted as text. | Add `check_glyphs()` and draw arrows, ticks, crosses and number circles as shapes/SVG. |

## Build QA round 1 — 19 Oct, 23:30 HKT

| Issue / finding | Root cause | Fix and prevention rule |
|---|---|---|
| A tracked word separated from punctuation ('falling .') or suffix ('She play s'). | `para()` token spacing/gluing was incomplete. | Glue no-space tokens and prevent a glued suffix/punctuation mark wrapping alone. |
| 1.2 cards/icons, 2.1 irregular forms/examples, level XP area and hook bubbles were hard to read/balanced poorly. | First implementation used unreviewed nominal placements. | Enlarge 1.2 text/icons; give irregular cards their own measured row; lower examples; widen XP bar and move its label clear of Kayla; increase hook-bubble font. Review full-resolution stills, not only code. |

## QA round 2 — 20 Oct, 00:13–00:37 HKT

| Issue / finding | Root cause | Fix and prevention rule |
|---|---|---|
| Snow White bubble lines produced orphans; a multi-word quiz placeholder wrapped and overlapped '(sleep)'. | Text was laid out token by token without a protected placeholder. | Test bubble width/line count numerically; make each quiz blank one protected token (placeholder length derived from the answer). |
| Library voice was 3 dB quieter than body voice. | Mono prepared voice becomes +3 LU when duplicated to stereo, while clip refs were mixed at their mono loudness. | Normalise placed clip refs to −15 LUFS stereo; use `STEMS=1` before judging stems. |
| Automated VLM claimed six non-existent defects. Real defects were small frequency chips, a four-second empty book panel and a shark entering from outside its comic. | A broad model review was trusted instead of verified frames. | Verify every automated claim against full-resolution frames. Enlarge chips; introduce book content at 0.6 s; raise shark from the comic/waves. |
| Kayla pronounced *mum* as American *mom*. `mumm`/`muhm` made it worse; ASR still wrote *mom*. | Setting `en-GB` and ASR spelling were mistaken for vowel verification. | Re-record only the affected sentence with `; British English pronunciation`, IPA-listen it, splice at the quiet pre-'And' boundary and match loudness. Do not trust ASR for vowel quality. |
| Captions/timing could drift after fixes. | Caption source was an earlier audio render. | Re-transcribe final audio after **every** timing/audio change, then rebuild both SRTs. |

## Teacher feedback round 3 — 20 Oct, 01:13 HKT; implementation about 01:37

| Issue / finding | Root cause | Fix and prevention rule |
|---|---|---|
| Intro did not identify Kayla's role. | The generic visual lacked a character introduction. | Add a measured game-style nameplate ('KAYLA' / 'your grammar study buddy') at her entrance. |
| Speech-bubble tail showed a horizontal base seam. | Box and tail had separately outlined masks. | Build one merged mask and distance-transform outline; never overlay an independently outlined tail on an outlined box. |
| Glowing `?` sat too near panel bottom. | Placement ignored glow/ink clearance. | Move from y=945 to y=895 and review glow bounds, not just object coordinates. |
| Signal-word chips were unexplained. | Textbook context was assumed. | Add labels: 'Habit words that go with the simple present:' and 'Time words that go with the simple past:'. |
| Past-continuous bars were not centred; `when`/`while` tips were unexplained. | Timelines and labels were placed independently. | Centre bars on timeline axes; add tip lines below examples 2/3. |
| `NO -ing ZONE` and flying `-ing` pill crowded each other. | Sign/right safe edge was not measured. | Leave right breathing space; shrink/route flying pill to sign with measured bounds. |
| 'PLOT TWIST!' and its next line misaligned. | Glow padding changed nominal text bounds. | Anchor text to visible ink (`gpad`), not image bounds. Align related lines by ink edge. |
| Cheat sheet was messy and 'CHEAT SHEET' failed to align. | Free-form tiles and unequal strip labels. | Use bullet tiles, hanging indents, aligned headings/text and equal strip widths. |
| After 00:18 Kayla clip was slow motion. | Retimer stretched the final idle/tail (intro 0.27×, transition 0.60×, outro 0.52×). | Keep tail at natural speed, trim it and cap tail handling (`max_tail 1.2`); never stretch clean audio to fit lips. |
| 'Give me five' hand was choppy/weird. | Tapered finger/blur approach produced webbing/thumb defects. | First improve taper/outline, then retain only the later SDF hand (round 4) after review. |
| 'house husband' remark was unnecessary. | Script carried an unapproved extra gloss into this condensed scene. | Remove it. Keep only teacher-approved explanatory wording. |
| End did not reach full black/silence. | End-card music/picture were not held through a true black ending. | Fade audio/picture together; hold black and silence to EOF. |
| 'NON-ACTION VERBS' appeared run together. | Fredoka kerned space+V too tightly. | Disable that kerning case / inspect visible spacing in pills. |

## Teacher feedback round 4 — 20 Oct, 02:01–02:25 HKT; implementation 02:15–02:35

| Issue / finding | Root cause | Fix and prevention rule |
|---|---|---|
| Snow White hook/return bubbles were unexplained. | Viewers were assumed to know page 52. | Add contextual labels above/between bubbles; every source excerpt must stand alone. |
| 1.2 label/icons were cramped; chips and 2.1 time words vanished too quickly. | Reading time and icon-edge clearance were not budgeted. | Re-space cards/label/chips, keep icons 48 px from edge, extend holds (1.2=2.0 s; 2.1=2.2 s). Never rush a text/chip row. |
| Hand remained broken near thumb. | Discrete shapes and blur cannot guarantee smooth joins. | Rewrite as one SDF: round-cone palm/fingers + polynomial smooth-min joins, analytic AA. Do not revert to `hand_v3_blur.py`. |
| `was preparing` highlight/glow covered too much; three past-continuous cases blurred together; tips flashed past. | Paragraph highlight used whole-line boxes; cards/voice pauses had insufficient separation. | Glow tracked **per-line phrase** boxes; make separate case cards; insert quiet-safe pauses (+0.7/+1.8 s) and 2.4 s hold. Highlight only intended words. |
| Countdown '1' was visibly off-centre. | Advance/font box centring ignored ink shape. | Centre circle digits on ink centroid. Apply optical centring to all pills/badges. |
| Quiz answers were too small; tick crowded panel bottom; NOW line touched 'NOW'. | Text/icon positions used box, not ink/baseline clearance. | Set 68 px answers on a measured baseline, move tick to y=902, and leave a measured 14 px NOW-to-line gap. |
| Use titles looked like highlighted verbs. | Pink/yellow were reused decoratively. | Use lilac for structural step titles; reserve semantic colours. |
| Edges of circles/other shapes were rough. | Native Pillow primitives were hard edged. | Apply 4× supersampled, premultiplied anti-aliasing to all RGB/RGBA primitive shapes. |
| First final check | — | Render 5: 302.53 s, −16 LUFS, 0.84 peak; black/silent end and 77 matched EN/zh-HK cues passed spot review. |

## Teacher feedback round 5 — 20 Oct, 02:44–03:04 HKT

| Issue / finding | Root cause | Fix and prevention rule |
|---|---|---|
| Noise/tail from *yesterday* appeared after an inserted pause. | The pause cutter cut at the ASR word end (10.32 s), while speech actually ended about 10.40–10.42 s. | Search 0–0.6 s after a word for the first ≥40 ms quiet run below −55 dBFS; cut at its quietest frame, use 8 ms fades, shift later words. Rebuilt cut at 10.47 s; final gap max −46/−47 dB. |
| Underline below 'in 2008' had a notch/broken run. | Separate rounded bars met at word boundaries; AA revealed the join. | Draw one underline run per tracked phrase per line. |
| 'Richard' and other left edges looked indented; chip baselines differed. | `textbbox()` ignores left side bearings and a paragraph pad was retained. | Measure visible alpha ink (`ink_cols`); crop/anchor text to visible ink. Centre pills horizontally by ink and vertically by cap/x-height metrics. Run `align_audit.py`. |
| Risk of accepting a transcription blindly. | One ASR and segment time windows are insufficient. | Require `verify_transcript.py`: final ASR vs script by global alignment; faster-whisper word timings for pause/cue windows; SRT integrity; A/B agreement. Round 5 passed 77/77 cue windows and 98.3% A/B (recogniser variants documented). |
| Stem measurements were stale. | `build/stem_*.wav` exist only when `STEMS=1`. | Regenerate stems immediately before audio measurements. |

## Teacher feedback rounds 6–8: *allowed* / final `-ed` saga — 20 Oct, 03:11–04:12 HKT

| Round / issue | Root cause and evidence | Fix / prevention |
|---|---|---|
| R6, 03:11: *allowed* sounded like 'allow-duh'. | Original SH had a −44 dB closure then −10 dB burst; blind listening heard `[laʊdᵊ]`. | Record A/B/C in sentence context; compare spectral high-frequency transient and neutral/reversed A/B tests. A alone beat original in both orders. Splice A with 5 ms fades and restore pause. |
| R6 test-control discovery | A leading paired prompt answered 'SECOND' 4/4; even unedited-line control claimed an edit. | Reverse all paired tests and include controls. Do not accept analyser 'edit heard' assertions. |
| R6 audible result | Spliced A removed burst (final post-vowel max −41 dB) but not audibility. | It passed general transcript QA but was only an intermediate fix. |
| R7, 03:30: `-ed` became inaudible under bed. | A's release was −44 dB, 33 dB below vowel and 14 dB below music. R6 had tested only 'not too strong'. | Add mandatory over-bed final-consonant check using `dcheck.py` and stems. |
| R7 choices | Original: −4.3 dB vs vowel / +14.4 over bed, 10 ms burst (too strong). A/D/F: about −35 to −40 dB (inaudible). E: −8.5 dB but 25 ms voiced tail; G: −14.4 dB but breathy noise. Approved *finished* was −12.4 dB vs vowel / +10.7 over bed, tail 0. | Tame the approved original release (8.942–9.020 s) rather than splice a bad new voice. `SH_tamed5`: −9.2 dB vs vowel, +9.4 over bed, 5 ms tail; `tamed8` softer fallback. |
| R7 analyser failure | Calibrated blind AI marked all eight candidates, including inaudible control A, 'exaggerated'. | Discard that listener result. Anchor judgement to acoustic measure + approved reference and final human listening. |
| R7 final, 03:38–03:45 | `SH_tamed5` final release −9.3 dB vs vowel and +10.1 dB over music/SFX (reference +10.7); no pause insertion; timeline restored 302.53 s. | Keep `SH_tamed5` as chosen reference; retain `tamed8` fallback only if teacher requests softer sound. Rebuild captions/YouTube/verification after any choice. |
| R8 options, 04:02 | Teacher needed a real-mix comparison rather than abstract claims. | Produce six labelled context clips over the real bed: untouched, −3/−5/−8 dB original releases, E splice, E with tail attenuated. Teacher accepted Option 3 (original release −5 dB / `SH_tamed5`) at 04:12. |

## Round 9–10 design-led correction — 20 Oct, 04:12–06:11 HKT

| Issue / finding | Root cause | Fix and prevention rule |
|---|---|---|
| Teacher said the completed PIL body looked like PowerPoint. | The initial renderer could be technically neat but not design-led enough. | Convert lesson graphics to deterministic HTML/SVG/CSS rendered frame-by-frame in Chromium; retain engine timing/Kayla/audio. Build and approve representative 1.2 and 2.2 prototypes before bulk conversion. |
| Focus dimming was unclear as a pedagogic treatment. | The prototype did not explain the choice. | Show with/without side-by-side explainer; teacher chose dimming plus 2.5 s full-brightness review after restore. |
| Formula tokens overlapped in 2.2. | DOM was measured in fallback fonts before async font load. | Explicitly load/check all Fredoka/Nunito faces before `init()` measures; make renderer fail if `window.ready` is false. |

## Round 11 design-led conversion — 20 Oct, 06:20–07:30 HKT

| Issue / finding | Root cause | Fix / prevention rule |
|---|---|---|
| Need to retain every approved visual/audio correction during conversion. | Rebuilding all scenes risks losing small prior fixes. | Make `DESIGN.md` and this log mandatory for scene builders; preserve labels, holds, solid blanks, real grammar recap, lilac structural labels, British spelling and no-glyph-shapes rule. |
| H/4.4 bubble text overflowed; highlight blocks were 74 px tall; tags overlaid prior line. | Manual 63-character line and `.hl` inherited 1.95 line-height. | Use measured/balanced 2+3 breaks, standard 34 px sentence lines, measured bubble size, and throw if line width exceeds bubble inner width. Reposition labels/question/tick by measured bounds. |
| 3.1/3.2 sign casing/counter gap wrong. | Unchecked CSS text-transform and fixed placement. | Use 'NO -ing ZONE'; measure 40 px sign-to-counter clearance. |
| 2.1 displayed `REGULAR (-ED)` and arrow crowded 'break'. | CSS uppercased the suffix and pair card used unmeasured spacing. | Force lowercase `-ed`; measure pair cards with 16 px around arrow and 24 px between pairs. |
| Quiz Q4 had uneven rhythm/crowding/countdown collision; Q3 duplicate tags; Q4 four tags wrapped. | Fixed coordinate template did not react to measured multi-line question/tag content. | Use 52 px/1.5 rhythm, 48 px blank container, countdown below measured question, one grammar tag plus useful tags only. Q3: 'no -ing' + Non-action verbs; Q4: Tenses in stories only. |
| 4.1 book and 4.3 card stood empty for about three seconds; level cards held too long. | Decorative frame appeared before voice-cued content; inherited 2.0 s level holds. | Bring book/spine in just before cue; cue cards at content; set all level holds to 1.2 s. |
| Final acceptance | — | Full design-led render 11: 319.6 s/5:19.6, 1920×1080/30 fps, −16 LUFS, 0.835 peak, black/silent end; 77 EN=zh-HK cues; transcript checks passed (A/B 98.1%, B/script 98.4%; only documented recogniser spellings). |
## Round 13 small visual revision — 20 Oct, 13:06–14:30 HKT
| Issue / finding | Root cause | Fix / prevention rule |
|---|---|---|
| H and 4.4 question mark too thin and unimpressive. | A 4.6-stroke outline icon was used as the scene's key signal. | `qToken()`: 126 px yellow disc, bold navy Fredoka '?', glow and small wobble; same footprint as the 4.4 mint tick disc, so ? → ✓ reads as a change of state. Never use a thin outline icon as a focal signal. |
| 'She plays.' too small in a large empty panel. | Example kept the 68 px sentence size of busier scenes. | A single short example in a mostly empty panel is scaled to fill the free band (132 px), vertically centred under the formulas; highlight only the target letters. |
| 1.3 `verb` and `-ing` chips had a gap. | `-ing` used a fixed x (914) instead of the measured end of `verb`. | Dock compound chips by measurement: `left = verbLeft + verbWidth − border` (as 2.2). Never place adjoining chips by fixed coordinates. |
| Plot Twist brain/eating icons weak or irrelevant. | Generic outline icons. | MIT Phosphor duotone `badge()` icons chosen for literal meaning (lightbulb, brain, key, fork-knife). |
| 4.1 right-column icons/chips not prominent or aligned; left story text 14 px from the page border. | Elements placed by separate offsets; text block top-aligned while the right column was centred. | One centred axis for badge, label and equal rows; measure ink padding inside every card (≥ 30 px) and centre the two pages' content on the same vertical centre. |
| 4.2 shark symbol messy. | Hand-built SVG shark. | Full MIT Fluent Emoji shark art in an illustrated beach comic panel with layered waves, splash and a burst '!' cue. Use real illustration assets, not hand-drawn paths, for a featured object. |
| 4.3 clapperboard icon broken. | Hand-drawn SVG clapper paths. | Phosphor `film-slate` (inside the story) and `globe-hemisphere-west` (real world) badges. |
| Countdown digits not prominent; '1' off-centre again. | ROOT CAUSE: `x = cx − (left + right)/2` (sign error) shifted a narrow '1' ≈ 5 px right; a flagged '1' also needs optical correction. | `inkGlyph()`: `x = cx − (right − left)/2`, then 60 % towards the ink centre of mass. Measure in the rendered PNG (box and mass centre within ±4 px, vertical ≤ 1 px). Countdown = 168 px navy timer disc with a yellow arc running down. |
| Quiz answers/tags too small for the space. | Sizes inherited from the first template. | Pills 86 px / 54 px text, tick 72 px, tags 54 px / 24 px, tags 108 px below the answer row; strike-through recomputed for the new pill height. |
| Delivered MP4 had been overwritten in earlier rounds. | No versioning step. | Copy the delivered MP4 and SRTs to `_vN` before every re-render; publish an accepted revision as a new release tag rather than replacing an old asset. |
| Transcript B could silently verify old audio. | `verify_transcript.py` caches `build/qa/final_audio_fw_words.json` on first run. | Delete the cache and re-crop/re-transcribe `bye.wav` (L3 t0 + 6.13 s) after every render. |
| `publish_assets.sh` omitted `proto/icons.js` and the icon sources. | The icon catalogue was added after the script was written. | Script now publishes `icons.js`, `design/phosphor*/`, `fluent_*.svg` and `ICON_LICENCES.md`; `init_project.sh` copies them into new projects. |
| Local skill edits vanished. | The account's stored skill is restored into the sandbox at the start of a new message; edits only persist once installed. | After every skill update: validate, sync the repo `skill/` copy and the private vault, and deliver `SKILL.md` for **Add to My Skills** (choose the universal update). |
| Final acceptance (v2) | — | Render 13: 319.6 s, 1920×1080/30 fps, −16.0 LUFS, peak 0.835, black/silent end; 77 EN = zh-HK cues; ALL CHECKS PASSED (A/B 98.1 %, B/script 98.4 %). |

## Future-topic defaults — 8 December 2026, 00:45 HKT

- **Introduction:** At 0:28 the reference video displays two Snow White passages, but Kayla samples verbs rather than taking students through the text. The earlier template treated a source puzzle as the default; context labels alone did not reduce the reading burden. After the reusable welcome, write a concise introduction whose visible example Kayla explains. Keep the grammar faithful to the teacher's pages; original wording is welcome. A puzzle and callback are optional.
- **Recap:** Near 5:01 the reference video puts four tense boxes and two further rules on one screen; the spoken lines simply introduce the cheat sheet and invite a screenshot. The template budgeted a single static sheet, not a spoken summary. Split crowded material into sequential sheets, give each a brief spoken takeaway and its own stable reading/screenshot hold. Use one sheet only when genuinely readable.
- **Scope:** These are production and review defaults for future topics. The reference video is not revised. Further motion treatments are proposals, not a replacement for the approved Neon Stream direction; prototype and obtain teacher approval before adopting a substantial redesign.

## The present and the past — 9 December 2026, 17:18 HKT

The 8 December note above described proposals at that time. The [December handover](present_and_past_rebuild_2026-12.md) records which prototypes Ken subsequently accepted and which he discarded. These decisions apply to the rebuild, not retrospectively to the October release.

| Observed defect or risk | Fix and check |
|---|---|
| The agreement note appeared under ‘I play.’; moving it right still left it too close to ‘She plays.’ | B v3: place the note beneath the right-hand sentence; measure the visible ink-to-divider gap in an encoded frame (45 → 101 px). Keep the full sentence intact on entry. Verified and accepted for the prototype. |
| ‘Change this effect’ was attached to 5.31 s of the numbered reel. A global colour change would alter four already-liked styles. | Map the frame to the correct chapter (#8), recolour keyed foreground classes only and preserve the double aperture. Verify the other 480 decoded frames and the AAC are unchanged. Ken accepted v2 at 17:18. |
| The older build contains a past-tense error example and silent quiz leads that were permissible under its then-current brief. | Keep the old build as evidence. For the next script: positive models only, five questions read aloud and a complete runtime ≤5:00. Inspect every scene and both subtitle tracks rather than patching just the annotated scenes. **Pending for the full lesson.** |

## Private shortened lesson — 9 December 2026, 19:23–19:29 HKT

The shortened script passed its first approval gate at 18:08:54. Visual revision 2 was supplied for private review;
its walker and cyclist were rejected at 19:23. Visual revision 3 remains private work in progress. These are new
standing prevention rules, not evidence that replacement media or the full lesson has passed QA.

| Observed defect or risk | Prevention and required check |
|---|---|
| Walker appeared to walk backwards; cyclist showed weak, rearward knee bending. Motion metrics had not established credible action. | Review actual neck/limb anatomy, planted and swing feet, weight transfer and complete knee/pedal cycles. Inspect the current encoded action at 1× speed at final display size and enlarged. Never certify anatomy or gait from pixel motion, frame counts or held poses. |
| An example sentence wrapped despite unused space on the right. | Use the full safe width at comfortable normal size; move/reflow competing art before wrapping. Never shrink text to force a fit. If a wrap is necessary, measure the actual loaded-font DOM at native width and break at a meaning boundary; verify the encoded result. Apply across comparable scenes. |
| An introductory remark needed a distinct contextual treatment, not a boxed example. Standing rule added at 19:29. | Fit a subtle tint to the remark's content plus inset padding, with fully rounded ends and dark legible text. Leave clear space before the unboxed example; do not decorate unrelated elements or timeline labels. |

Preserve delivered v2, its sources, signed wording and voice. Keep revision-3 recovery and review media private;
do not amend historical v2 or publish an unfinished programme as part of a skill sync.

## Private v3 annotation — 9 December 2026, 20:16 HKT

Ken's annotation at **16.20 seconds** of the private v3 review requested a highlight instead of the second underline
and more breathing space below each timeline. Classify both as reusable production/QA rules; the annotation is a
revision request, not acceptance. V3 remains preserved; isolated short04 revision 4 is private WIP.

| Reported defect or risk | Prevention and required check |
|---|---|
| Nested suffix emphasis produces two underlines beneath the same verb/phrase. | Retain the primary whole-verb/phrase underline; replace only its nested inflectional suffix's second underline with a contrasting fill highlight. Keep the suffix attached and readable across reveals. Leave independent suffix marks without a parent underline unchanged. |
| Timeline content crowds another band or the screen bottom; axis-based placement misses lower labels, notes or brackets. | Measure the complete visible band bounds, including in-between entrance poses. At 1080p target roughly ≥48 px between bands and ≥64 px to the frame bottom where practical. Record minimum gaps and controlling elements; verify the current encoded result at full resolution and final viewing size. See `engine_and_design.md` and `qa_checklist.md`. |

This entry records documentation requirements only. Revision-4 implementation, encoded QA and teacher visual review
remain separate gates; no full lesson render, media release or project-setting change forms part of this sync.

## Private v4 feedback — 9 December 2026, 20:50 HKT

Ken requested more breathing space above the timelines, consistent 'Now' typography, both Now anchors moved left,
and greater separation between '8:00 yesterday' and Now on the second timeline. He explicitly made aesthetics a
standing priority. Preserve delivered v4 and earlier files; short05 revision 5 is private WIP, not accepted or released.

| Reported defect or risk | Prevention and required check |
|---|---|
| Space above a timeline looks cramped although its axis clears the sentence. | Inspect a full clear band across the occupied width from the preceding sentence's lowest ink, including underline/highlight, to the highest actual figure/mark. Include moving poses. Preserve lower/inter-band/bottom gaps rather than transferring crowding downward. |
| 'Now' and 'NOW' differ, and the two anchors sit too far right. | Use 'Now' in matching font, case, weight and size with the same label offset; align paired markers on a shared inset guide. For this revision move both anchors left together. |
| '8:00 yesterday' crowds Now on the second timeline. | After moving Now, separate the earlier event/time label further left. Measure nearest visible edges of the groups and require an evident horizontal gap at final viewing size, not only non-overlap. |
| A collision-free arrangement is still visually unbalanced. | Treat aesthetics as an acceptance criterion. Review the whole composition's hierarchy, alignment and negative space; record native encoded and final-size optical checks. Use composition-specific spacing, not fixed coordinates for every layout. |

This entry records standing requirements only. Revision-5 implementation, encoded optical QA and teacher review are
separate gates. No user attachment or private review media is distributed by the documentation/skill sync.

## Private v5 feedback — 9 December 2026, 21:20 HKT — heading interpretation superseded

Retain this entry as chronology only for the heading interpretation and the then-current removal scope. Ken corrected
the heading boundary at 21:39:48 HKT; use the following entry and active design/QA rules. The separate tinted
contextual-label-to-example correction remains valid and unchanged. The skill is enabled again; the earlier
no-restoration/no-card restriction below applied to that earlier sync, not the newly authorised local-source update.

Ken expressly confirmed both: more space from actual heading ink/highlight to its following divider, and more space
between a tinted contextual label and its example. Apply each relationship wherever comparable. The request is not
for an additional dark-masthead margin. Preserve every v5 timeline, Now-anchor, lower-clearance and aesthetic rule.

Record two independent baseline/revised pixel measurements: `heading_divider_gap` from the heading's lowest visible
ink/underline/highlight to the divider's top stroke edge, and `context_example_gap` from the capsule's bottom visible
tint/border to the example's first visible ink/highlight. Use the measurement definitions in `engine_and_design.md`
and the separate gates in `qa_checklist.md`. No universal pixel threshold was specified. Implementation, measurement
results and encoded acceptance remain pending; this entry is a production rule, not a claim that v6 media passed.

The environment reported removal of the managed skill at 21:20:45 HKT. Respect that removal: this authorised
documentation correction updates version-tracked public/private source packages only. Do not restore the account
skill or an absent `/home/ubuntu/skills/kslo-grammar-video`, deliver an installation card, generate/publish media,
edit earlier versions or save project settings as part of this correction.

## Private v6 correction — 9 December 2026, 21:39:48 HKT

Ken means breathing room ABOVE 'Simple past · Finished', from the dark mast's lower visible edge to the uppermost
printed title, including suffix/highlight extents. Apply the same measurement to comparable relationships:
`mast_heading_gap = heading_top_visible_y − dark_mast_bottom_visible_y`. Supersede the 21:20 heading-to-lower-divider
interpretation. Preserve a reasonable lower divider gap; do not blindly expand it as if it were the request.

Preserve the independent v6 tinted contextual-label-to-example correction exactly, including its visible capsule
boundary, unboxed example and separate baseline/revised measurement. Keep all v5 timeline, Now-anchor, lower-clearance,
safe-zone, readable-type and aesthetic rules. Active definitions are in `engine_and_design.md` and `qa_checklist.md`.

The skill is enabled again but its stored/local copy trails the common latest public/private source package.
Compare all package files before updating the editable local source; preserve any unique changes and stop on divergence.
Validate and sync the full package, then deliver the verified source `SKILL.md` link without waiting for installation.
Account installation remains the owner's choice. This is a small documentation-only sync: leave historical v6 media
and state, topic INDEX/NOTES, production code, project settings and prompt/cards unchanged. Generate or publish no media;
rendering, encoded optical QA and teacher acceptance remain the media owner's separate gates.

## Continuous-action interval convention — 9 December 2026, 21:48 HKT

Ken approved arrowless continuous strips across this lesson's timelines and comparable future series timelines.
The coloured continuous-action interval must use the same plain round cap at BOTH ends. Remove only its arrowheads;
neither coloured end may remain pointed, triangular, chevron-shaped or arrow-like. Keep the strip continuous and
its action-in-progress meaning, timing and semantic colour intact, including reveal states.

The separate thin neutral chronological axis may retain its directional arrow, as in the chosen example.
Leave grammar-transfer arrows and event markers unchanged. Limit the convention to comparable action-in-progress
timeline intervals; do not apply it to everything in unrelated videos or amend old accepted media/releases.

Preserve every v7 rule, including the corrected upper mast-to-heading optical gap, and the independent v6 tinted
contextual-capsule-to-example correction. Retain upper/lower/inter-band/bottom timeline clearances, matched inset
'Now' anchors, earlier-time separation, nested suffix emphasis, safe zones, readable type and whole-screen aesthetics.
The active construction rule and media check are in `engine_and_design.md` and `qa_checklist.md`.

This documentation owner updates, validates and syncs only the authorised skill sources and documentation commits.
Keep the durable revision-8 result at `short08/records/revision8/RULES.md` and deliver the source `SKILL.md` link.
Do not access attachments, generate/upload/publish media, edit topic INDEX/NOTES or web scene files, alter settings,
or wait for installation. Reconcile a trailing local snapshot only when its complete package is a verified ancestor
with no unique edits; stop on divergence. Documentation completion does not await actual media QA. Implementation,
encoded optical QA, programme acceptance and publication remain separate gates; no media PASS is claimed here.

## Teaching-point suffix clarification — 9 December 2026, 21:50:33 HKT

Ken corrected the earlier blanket suffix-emphasis instruction: 'Only highlight and underline inflectional suffixes
that are part of the grammar point being taught.' Apply that scope before selecting a highlight or underline.
In 'Two actions at the same time', keep the plural '-s' in 'actions' plain. Mark the endings in 'plays', 'walked'
or 'walking' only where directly taught. Keep headings, labels, incidental examples and quiz instructions plain
by default. A future noun-plural topic may emphasise the plural morphology it actually teaches; do not ban all
noun plural marks. Preserve relevant phrase underlines and no double underline: a taught nested suffix uses
contrasting fill, while independent taught suffix marks may remain. Remove incidental suffix emphasis.

The active scoped rules replace blanket wording in the skill, standing requirements, current December body brief,
script-writing reference and design/QA checks. Historical correction entries remain chronology, not permission to
reintroduce blanket marking. Preserve all v7 spacing and timeline rules, the independent v6 contextual capsule
correction and the 21:48 arrowless round-capped interval convention. Record this as a separate documentation
commit and sync the public skill package and private vault with the same guards. Leave topic INDEX/NOTES, scene
files, media, historical releases and settings unchanged. Documentation completion and source delivery do not
await installation or media QA; rendering, encoded checks, teacher acceptance and publication remain separate.

## Private v9 spacing standard — 10 December 2026, 03:05 HKT

Ken explicitly made the padding above 'Simple past · Finished' in private v9 at **2.12008 s** the guide for comparable
first-body-content layouts. He explicitly included 'Today · In progress now' at **9.518316 s**. This refines the
21:39:48 HKT upper-gap correction; the earlier heading-to-lower-divider interpretation remains superseded.

The supplied 1920×1080 reference ends the header at row y105 and starts the paper at row y106. The first heading
foreground appears at row y147, leaving **41 clear rows**, y106–y146. Measure the physical visible top of the first
foreground heading, including highlight extents. If the title sits in the mast, measure to the first context pill's
complete exterior top instead. Use `first_foreground_top_y − first_paper_row_y`; scale the 41-row guide proportionally
at other resolutions. The last-header-row-to-first-ink index difference of 42 includes an occupied endpoint.

Do not substitute font-box padding, capsule inset padding or capsule-to-example spacing. Calibrate comparable
header/paper/first-body-content compositions only; unrelated hero/title and ruled compositions retain their own
spacing. Keep the independent v6 capsule-to-example correction, reasonable lower heading gaps, v5 upper/lower/
inter-band/bottom timeline clearances, matched inset 'Now' anchors, earlier-time separation, safe zones and readable
type. Preserve teaching-point suffix scope, no double underline and arrowless round-capped action intervals.
The active guide is [L19](requirements.md#layout-clarity-and-reading-time), with definitions in `engine_and_design.md`
and separate media checks in `qa_checklist.md`.

Record this documentation-only update at `short10/records/revision10/RULES.md`. Validate and sync the complete skill
package in the public skill copy and the private vault through the vault script after checking local/remote divergence.
Leave public production INDEX/NOTES, source, video, historical releases and account settings unchanged. Use no upload
file tools and install no account skill. Documentation completion does not wait for media QA; this spacing decision
approves the guide, not the whole private v9 programme, encoded QA or publication.

## Spoken visual-to-grammar teaching link — 10 December 2026, 03:42 HKT

Ken's two annotations on private v11 at **3.759521 s** and **22.147291 s** identify teaching gaps. They are supplied
feedback, not accepted replacement wording or evidence of recorded drafts. Do not revise delivered v11 in place.

The earlier L5/script-writing guidance relied on contextual labels and 'LONG = past continuous / SHORT = simple past'
coding. That shorthand left the visible relationship's meaning and grammatical reason for viewers to infer, and
could imply an inaccurate duration rule. Existing timing and transcript gates did not separately require recorded
evidence that the final soundtrack actually explained the visual.

After a teaching timeline or similar visual presents a concept, have Kayla state naturally what its visible
event/relationship means, why the named form fits, and how this applies to the actual example. On a bell/walking
contrast, name 'bell rang' as a completed event in the simple past and 'was walking' as an action in progress in the
past continuous; link them at the depicted past moment. Teach meaning/viewpoint, not a universal duration rule or
`when`/`while` choosing tense. Replace the old shorthand with meaning-based labels.

Plan reveal → spoken explanation → preserved silent reading hold, with the normal bed allowed through the hold.
Do not substitute longer holds, labels or added text panels for speech. Avoid duplicate wording, decorative-art or
physical-axis narration and repeated explanations on every recap; keep each required recap takeaway. Preserve all
existing spacing, suffix-scope, arrowless-interval, source-fidelity, approval, audio and runtime constraints.

Record the script-stage teaching-link audit and exact approval status before recording. Separately listen to the
actual final encoded audio without looking, then with its picture; log file/hash, time ranges, listener/method,
findings and status per `qa_checklist.md`. Drafts remain **not recorded and not accepted**; script approval, final
listener QA, teacher acceptance and publication are separate states. This entry records the reusable requirements
only. Actual script proposals, production records, recording, render and media/listener QA belong to the project
owner; none is performed or passed by this skill-only sync.

## Private v12 ongoing-walk slowdown — 10 December 2026

Ken annotated the private v12 preview at **30.515524 s**: the walker slows unnaturally after the bell while the walk
is still in progress. The supplied source finding identifies explicit post-bell `room*age/(age+room/speed)` travel
in v12 `past.js`, with pose driven by distance. An ease-out travel tail was used where the action needed to continue;
distance-driven pose can carry that slowdown into cadence. Record this as reported feedback and source diagnosis,
not an independent inspection of the attachment or a verified media repair.

For this lesson and comparable future ongoing actions, reject easing out at a mid-action event or to fill narration
or fit the screen. Plan travel distance, screen scale, marker location and available track/duration together around
a natural validated gait. Keep consistent natural speed and cadence while preserving the cue, visibility and
existing clearances. Reserve genuine deceleration for a semantic stop, such as school arrival. Apply V8 and the
ongoing-action construction and QA rules in `engine_and_design.md` and `qa_checklist.md`.

Require actual encoded 1× playback on both event sides, around the reported time and through the action's end, at
normal display size and enlarged. Compare equal-window velocity, cadence and planted-foot support as diagnostics;
they never replace believable-motion review. Record current file/hash, timing mapping, ranges, methods and findings.

This is a targeted skill-policy update only. Preserve v12 and all other media unchanged; leave scene code, public
topic INDEX/NOTES, project settings and account installation to their authorised owners. Save sync evidence in
`short13/qa/v13/skill`; validate and re-read the changed skill files, compare local/public/vault packages and remote
histories before edits, guard divergence, and verify committed copies including anonymous public raw bytes.
Use the official private vault script without force and report exact public/vault SHAs and the local SKILL.md path.
Implementation, replacement encoded QA and teacher acceptance remain pending with the media owner.

## Naming the -ing label — 10 December 2026, 07:20:28 HKT

Ken's private v17 annotation at 23.696548 s supersedes the earlier one-syllable suffix treatment.
The live plus/with/take/so no `-ing` → `ing` respellings encouraged /ɪŋ/ when naming the label.
For all new or explicitly revised Kayla grammar videos, use the TTS-only bounded standalone-label map
`-ing` → `I, N, G`, targeting three distinct English letter names /aɪ ɛn dʒiː/.

Keep whole words natural, canonical `-ing` on screen/in captions and the approved shared sentence unchanged.
Leave `-ed` teaching, unrelated respellings, historical records and older publications intact.
Run the reusable generator's `test_tts_pronunciation.py`; then require actual normal-speed final-mix listening
for all three letters and clean joins. Functional text tests and ASR do not prove pronunciation.
This documentation/generator update performs no media edits and leaves final listener QA with the media owner.

## Quiz presentation, countdown ticks and single bell ding — 10 December 2026 (v19–v24)

Across private reviews v19–v24 of *The present and the past*, Ken refined the quiz and section hand-off:
- Placed Kayla enlarged with lip-sync at bottom-right of quiz screens and moved the countdown timer to top-right in
  the question row.
- Removed hyphens after `+` in suffix formulas (`watch + es`), highlighted `es`, and added spoken `-es` explanation.
- Replaced generic small icons in teaching scenes with transparent-background illustrations where imagery aids meaning.
- Selected #6 rising chevrons into and out of the ‘Five questions’ intro card (rights clearance still required before
  any public publication of sourced overlays), paired with 3–2–1 countdown ticks and a single clean 0.70 s bell ding
  (`ding.wav`, SHA-256 `2aab71c5f4e6067004542155d0464472e31e56575d5ea268f1d354cad6d08285`).
- **Teacher approval:** private v24 quiz excerpt (`Kayla_quiz_v24.mp4`, SHA-256
  `25fcced242e8f8a396ba721e29f50b16995ea85e0b1c0a69961e7528908b37b3`) accepted on 10 December 2026, 16:35:59 HKT.
  Nothing published.

## Kayla hair-colour shift across scene joins (BT.601 JPEG vs BT.709) — 10 December 2026 (v25)

- **Defect:** Ken reported a visible shift in Kayla's hair colour between 8.66 s and 9.27 s in private v24.
- **Root cause:** `v23/tools/native.py` captured full-range BT.601 JPEG frames from Chromium and piped them directly
  into FFmpeg with `-colorspace bt709` metadata tags without converting the YUV matrix or range. That distorted
  rendered hues on `13.mp4` and `Q1.mp4` relative to canonical sRGB sprites (no sprite or geometry change occurred).
- **Fix:** Switched capture to lossless sRGB PNG frames and explicit FFmpeg RGB → limited-range BT.709 conversion
  (`scale=in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p` with matching BT.709 VUI tags) in
  `v25/engine/native_colour_safe.py` and `v25/tools/build.py`.
- **Verification & approval:** Private v25 (`Kayla_quiz_v25.mp4`, SHA-256
  `d2d9d249e0fff226dd67016550b74dccee15dd5cb8e56abd9c61205bf0efebb4`) matched canonical Kayla hair colours across
  joins with byte-identical audio to v24 (−16.25 LUFS, −1.92 dBTP, 739 frames). Accepted by Ken on 10 December 2026,
  16:56:06 HKT. Prevention rule added to `engine_and_design.md` and `qa_checklist.md`. Nothing published.
