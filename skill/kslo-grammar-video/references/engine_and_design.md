# Engine and design system

Use this reference after `scripts/fetch_assets.sh` and `scripts/init_project.sh`. Let `$P` mean the new project directory and `$A` the cloned public asset repository (`~/kslo-grammar-video` by default). Read **`$A/engine/proto/DESIGN.md`** in full before designing or delegating any lesson scene; it is the detailed scene-builder brief copied to `$P/proto/DESIGN.md`.

The October design brief below is a reference implementation. For the December rebuild, use the [accepted Editorial Type B layout and transition recipes](present_and_past_rebuild_2026-12.md); preserve the shared series identity and technical QA.

## What renders a video

The production is a 1920×1080, 30 fps local render. It has two composited graphic layers.

1. **Python base layer** (`render/engine.py`, `render/gl.py`, `render/scenes.py`) renders the violet background, header/logo, lesson panel, Kayla, base-library scenes and sound/timeline metadata.
2. **Design-led HTML layer** (`proto/shell.html?s=<SID>`, `proto/lib.js`, `proto/scenes/<SID>.js`) renders transparent lesson graphics in headless Chromium/Playwright. `build.py` alpha-composites this layer over the base frame.

For design-led scenes, the engine still owns timing, Kayla, background and header, but disables its old PIL lesson graphics/panel. `NO_HTML=sid1,sid2` or `NO_HTML=all` deliberately forces the old PIL body look for a comparison only; it is not a production style choice.

### Kayla without per-scene video generation

Kayla is a layered PNGtuber:

- `sprites/kayla_base.png` or `kayla_thinking.png` is the base.
- Eye and mouth face patches listed in `sprites/sprites.json` create blink, wink, surprise and RMS-driven lip flap without generated video.
- The engine switches mouth from closed/half/open from 30 fps voice RMS, applies deterministic blinks and can cue expressions/pose/shake/bounce.
- Library scenes use keyed, retimed Seedance clips; their clean WAVs are mixed separately.

Use these layouts (Kayla centre x, top y, height; panel right edge):

| Layout | Kayla | Panel / safe lesson region |
|---|---|---|
| `std` | (1660, 330, 1000) | panel ends x=1170; keep lesson graphics left of about x=1130 |
| `small` | (1730, 700, 560) | panel ends x=1400; avoid Kayla's lower-right area |
| `large` | (1460, 110, 1350) | no panel; keep teaching content x=90–760 |
| `off` | no visible avatar | opening/end-card use |

The engine eases layout changes over 0.5 s. Treat per-frame `kaylaAt(t)` and `panelAt(t)` as authoritative, rather than assuming a static safe area.

## Project map

```text
$P/
├── render/              # Python engine: build.py, engine.py, gl.py, scenes.py, hand.py
├── proto/               # HTML scene layer: DESIGN.md, shell.html, lib.js, layer.py
│   ├── scenes/          # <SID>.js; _level.js for 1.0–4.0, _quiz.js for Q1–Q4
│   ├── holds/           # <SID>.txt: seconds after voice ends
│   ├── assets/          # scene-specific exported assets, if truly needed
│   └── cues/            # optional inspection JSON written by layer.py
├── scripts/             # source-topic, TTS, captions and QA helpers
├── audio/               # vo/, vo_prep/, refs/, music/, sfx/, tts_lines.json, takes.json
├── clips/{raw,retimed}/ # library source and retimed keyed clips
├── sprites/, design/, fonts/, brand/
├── build/               # stills, segment MP4s, video.mp4, mix.wav, timeline.json, QA files
├── output/              # final MP4, both SRTs and YouTube text
└── reference/           # copied rebuildable reference-topic source material
```

`init_project.sh` copies the engine/assets and rewrites the original absolute paths. Run its smoke test before changing a topic:

```bash
bash /home/ubuntu/skills/kslo-grammar-video/scripts/fetch_assets.sh
bash /home/ubuntu/skills/kslo-grammar-video/scripts/init_project.sh "$P"
cd "$P/render"
python3 build.py timeline
python3 build.py stills 2.2 27.5
```

## Timing model and build commands

For a voice scene, nominal duration is:

> **lead + prepared voice duration + hold**

The normal lead is 0.3 s. A file `proto/holds/<SID>.txt` overrides the hold **after the voice**. For a focus-dimmed sequential scene, use `3.9` (review restoration + 2.5 s full-brightness review). For a level card use `1.2`; give other text a deliberately chosen reading hold.

For a concept-bearing timeline or similar explanatory visual, coordinate its reveal with the approved spoken
meaning → named form → actual example link (`script_writing.md`). Show the relationship before its interpretation,
keep its supporting example visible during speech, then preserve a separate stable silent reading hold; the bed may
continue. Added explanation increases the speech budget; it must not consume the hold. Cue from the selected current take,
not an earlier word map. Use meaning-based labels; no duration/connector shorthand or extra prose panel substitutes
for Kayla's explanation. Record reveal, explanation and hold intervals and check the current encoded picture/audio
per `qa_checklist.md`. Keep decorative art and physical-axis description out of narration unless they teach the concept.

Run commands from `$P/render`:

```bash
python3 build.py timeline                         # scene starts, durations, total
python3 build.py stills 2.2 3 15 27.5            # full-resolution key stills
python3 build.py sheet                            # three 640×360 review moments per scene
python3 build.py sheet H 1.2 Q1                  # selected contact sheets
python3 build.py render 2.2                      # changed segment only
python3 build.py render H 1.2 Q1                 # selected segments only
python3 build.py render                           # all segments + concat build/video.mp4
STEMS=1 python3 build.py audio                    # mix + voice/SFX/music stems + timeline
python3 build.py mux                              # AAC MP4 in output/
```

A full reference-sized render took about **10 minutes** using the six-worker render pool (design-led segments about 0.26 s per frame). Re-render only changed SIDs while reviewing; before final delivery run a full build and all QA. If a timing/graphics change affects the final programme, rebuild `audio` and `mux` after the required segment render; do not reuse stale captions/timeline.

## HTML scene contract

Each scene is one deterministic file, `$P/proto/scenes/<SID>.js`:

```js
(() => {
  // scene-local CSS may be injected here
  window.init = function (cues) {
    // build DOM, measure after fonts, register fx(t, name, gain)
    return { /* optional diagnostic info */ };
  };
  window.seek = function (t) {
    // set every style solely from scene-local t
    return true;
  };
})();
```

- `shell.html?s=<SID>` loads `lib.js` then the scene. It accepts `?f=_level` or `?f=_quiz` for shared templates.
- `init(cues)` builds once; `seek(t)` must be a **pure function of time**. No CSS transitions/animations, Date, requestAnimationFrame state, unseeded randomness or frame-order dependency: frames render in parallel/out of order.
- Wait for `window.ready` before measuring text. A fallback-font measurement previously made formula tokens overlap.
- `layer.py` opens Chromium at 1920×1080, checks page/console errors, calls `boot(cues)`, calls `seek(t)`, and takes transparent screenshots. It writes HTML scene SFX into `build/html_sfx.json`; these replace the old scene SFX.
- Generate inspection cues with `python3 ../proto/layer.py cues 2.2`; `CUES` provides `sid`, `dur`, `t0`, `fps`, `lead`, `voice_end`, word timings, per-frame panel/Kayla values, level/label and expression cues.

Useful `lib.js` API: `cue(phrase, n, end)`, `fx(t,name,gain)`, `panel()`, `followPanel()`, `panelAt()`, `kaylaAt()`, `masked()/reveal()`, `sentence()/riseWords()/sweep()`, `icon()/drawIcon()`, `badge()/popBadge()` (solid rounded icon badges), `inkGlyph()` (ink-centred + optically corrected single glyph on a canvas: countdown digits), `qToken()/animQToken()` (bold yellow '?' disc), `hrule()`, easing functions and `exitLift()`. Do not edit shared `lib.js`, `shell.html`, `layer.py`, `build.py`, `engine.py` or `gl.py` for a normal scene task.

## Sentence width and introductory remarks — 9 December 2026

Keep a complete main example on one line whenever it fits at a comfortable normal reading size. Use the full safe
content band, including unused space on the right. Header, avatar, panel padding and other teaching elements remain
real constraints; a diagram's inherited column is not. Move art below or beside the sentence, reflow the composition
or resize competing art before wrapping. Keep teaching text dominant. Never reduce the font size merely to force a fit.

Measure at the native 1920×1080 render size after `window.ready` and `document.fonts.ready`. Use the actual example
DOM with its final font, weight, letter spacing, suffix spans, highlights and punctuation. Measure an unconstrained
no-wrap copy's `getBoundingClientRect().width` against the safe band's inner width; include highlight/container padding.
Use `Range.getClientRects()` or equivalent line-box inspection to confirm the final line count. Do not predict width
from character count or a different font. Keep the measurement and chosen layout in the scene QA record.

If the example still cannot fit without crowding, wrap at a meaningful phrase/clause boundary. Keep verb phrases,
inflectional endings and punctuation attached. Check every reveal state and the finished sentence in native stills,
then the actual encoded hold. Wrapping is a measured exception, not a default template choice.

For a remark that introduces the main example, such as 'Two actions at the same time', use a subtle tinted capsule.
Fit its width to the content plus inset padding; use fully rounded ends (e.g. `border-radius: 999px`) and dark,
high-contrast text. Keep clear space between the capsule and the example's visible ink. Do not box the sentence,
stretch the capsule across the full row or apply the treatment to unrelated text or ordinary timeline labels.
Check the capsule's bounds, text contrast and separation at full resolution and final viewing size.

## Teaching-point scope for suffix emphasis — 9 December 2026, 21:50:33 HKT

Highlight or underline only inflectional suffixes that form part of the grammar point being taught on that screen.
This supersedes the earlier blanket instruction to emphasise all inflectional suffixes in context. In the contextual
label 'Two actions at the same time', keep the plural '-s' in 'actions' plain: this screen teaches simultaneous actions,
not noun plurals. Emphasise '-s' in 'plays', '-ed' in 'walked' or '-ing' in 'walking' only where that ending is directly
taught. Headings, labels, incidental examples and quiz instructions remain plain by default. Do not auto-mark every
word ending or apply emphasis merely because a word is inflected. A future topic that teaches noun plurals may
emphasise the plural morphology it actually teaches; noun suffixes are not categorically excluded.

Map each planned suffix mark to the approved current grammar point and exact characters before building/reviewing.
Keep irrelevant suffixes plain in all reveal and hold states. Retain relevant phrase underlines and the no-double-
underline construction below: a taught suffix inside an underlined phrase uses contrasting fill, not a second line.
Independent taught suffix marks without a parent underline may remain; incidental marks must be removed. Preserve
the v7 upper-heading gap, independent v6 capsule gap and approved arrowless continuous-action interval convention.

## Nested suffix emphasis and timeline bands — 9 December 2026, 20:16 HKT

Apply the current teaching-point scope above first. Keep a relevant primary underline beneath the whole verb or verb
phrase. When its directly taught inflectional suffix needs emphasis, replace the nested second underline with a
contrasting fill highlight behind the suffix letters only. Keep the suffix attached, legible and morphologically
correct throughout the reveal. Preserve the existing semantic palette and surrounding wording. Keep independent
taught suffix marks with no parent underline; remove incidental suffix emphasis. Never highlight whole sentences.

Give each timeline a separate band, including its axis, ticks, action marks, labels, notes, brackets and relevant
illustration. Measure the union of their actually visible bounds after fonts load and transforms apply. The lowest
visible label, note or bracket sets the bottom clearance when it extends below the axis. Do not measure from the axis
or nominal container alone. Use visible ink for text; include stroke and fill extents for graphics.

At native 1920×1080, target roughly ≥48 px of clear vertical space between neighbouring bands and ≥64 px from the
lowest visible timeline content to the frame bottom, where practical. For other render sizes, scale these targets
proportionally. Measure `next_band_top − previous_band_bottom` and `frame_height − lowest_band_bottom`. Apply any
stricter panel/header/avatar safe-zone rules too. Reflow or move a whole band rather than shrinking readable type.

Check the entrance, busiest state, stable hold and exit, including in-between entrance poses. Record the minimum gaps,
the elements setting each bound, timestamps/frame indices and any justified exception in scene QA. Verify the actual
encoded result at full resolution and final viewing size; a settled frame alone cannot pass this gate. Treat this as
a reusable production/QA rule. Documentation sync does not certify an implementation or advance teacher approval.

## Polished timeline composition — 9 December 2026, 20:50 HKT

Treat aesthetics as an acceptance criterion. Balance the whole screen, preserve a clear teaching hierarchy and use
deliberate guides and negative space. A technically non-overlapping layout still fails if it looks crowded or uneven.

Check the **full clear band above** each timeline across its entire occupied horizontal span. Its lower boundary is
the highest actual visible figure or mark: include the full character pose, action marks, ticks, labels and strokes.
Its upper boundary is the preceding sentence's lowest actual ink, including the full phrase underline or highlight.
Record `above_gap = highest_timeline_ink_y − preceding_sentence_last_ink_y`. The whole intervening band must be clear;
a local gap over the axis or a nominal container margin cannot pass while a figure rises into it elsewhere.

Keep the existing clearances below the last visible ink, between timeline bands and to the frame bottom. Do not gain
space above by sacrificing the lower gaps, readable type or safe zones. Recompose the sentence/art/whole bands if needed.
Inspect the moving figure's highest pose and every reveal state, not just a settled still. Record the controlling
bounds and the minimum gaps alongside the chosen scene-specific spacing; verify native encoded frames and final-size
playback. The existing 48/64 px targets remain practical guides, not a universal margin above every timeline.

Where paired timelines compare the same present anchor, label both **'Now'**, with the same font, case, weight and size.
Align the Now ticks on one shared guide and give labels the same offset from their ticks. Inset this guide enough
from the right safe edge to leave visible room for labels and the axis continuation. Keep the earlier event mark
and its time label clearly to the left, with an evident horizontal gap from the Now marker/label at viewing size.
Measure the gap using the nearest visible edges of the two groups, including label ink and strokes, not tick centres
alone. Choose and record a deliberate gap appropriate to the composition; a barely positive gap is not sufficient.

For the current annotated comparison, first move both Now anchors left together, then separate **'8:00 yesterday'**
further from the second Now. Review the resulting horizontal and vertical balance together. This movement order and
specific time label belong to that revision; other layouts inherit the consistency, inset and clear-gap principles,
not an arbitrary coordinate, minimum distance or requirement that unrelated timelines share a present anchor.

## First-body-content and contextual-example optical gaps — guide approved 10 December 2026, 03:05 HKT

Ken made the padding ABOVE 'Simple past · Finished' in private v9 at **2.12008 s** the standard for comparable
first-body-content layouts. Apply it explicitly to 'Today · In progress now' at **9.518316 s** and comparable future
series situations. This refines the 9 December, 21:39:48 HKT upper-gap correction; the 21:20 heading-to-lower-divider
interpretation remains superseded. Link the implementation and QA record to [standing requirement L19](requirements.md#layout-clarity-and-reading-time).

At the supplied 1920×1080 reference, the header's last visible row is **y105** and the paper's first row is **y106**.
The heading's first visible foreground row is **y147**. Rows y106–y146 are therefore **41 clear rows**. Use
`first_body_clear_rows = first_foreground_top_y − first_paper_row_y`, giving `147 − 106 = 41`. The historical
last-header-row-to-first-ink index difference is `147 − 105 = 42`; it includes an occupied endpoint and is not the
clear-row count. Record both physical boundaries consistently; do not change the standard by an off-by-one conversion.

Measure to the **physical visible top edge** of the first foreground heading, including any suffix, highlight or
stroke extending above its letters. When the title sits in the mast, use the **first context pill's exterior top**
(complete visible tint/border), not the text inside it. Measure the rendered foreground after fonts and transforms.
Calibrate the clear upper band to the 41-row guide; at another proportional 16:9 resolution use `41 × frame_height / 1080`
and record raster rounding. Do not use CSS/font-box padding, padding inside the capsule or the capsule-to-example gap
as a proxy. Inspect the full occupied span for intervening foreground content.

Apply this guide only to comparable header/paper/first-body-content compositions. It is not a universal top margin
for unrelated hero/title screens or ruled compositions. Keep the accepted B v3 example-to-divider reference separate.
Preserve a reasonable gap below the heading and its following divider without blindly expanding that gap.

Retain the independent v6 tinted contextual-label-to-example correction. For that relationship measure
`context_example_gap = example_top_visible_ink_y − contextual_capsule_bottom_visible_y`.
Use the capsule's complete visible tint/border extent, not just the label's text baseline; use the example's actual
first visible ink/highlight extent. Retain the content-width rounded capsule, inset padding, dark legible text and
unboxed example. Increase this gap independently against its baseline; the 41-row upper-body guide does not set it.

Measure after final fonts and transforms at native 1920×1080. For each applicable relationship, record baseline and
revised visible bounds, gap in pixels, controlling elements and timestamp/frame index. Check entrance/reveal, busiest
state, hold and exit; record the minimum gap when both elements are visible. Compare first-body clearance with the
scaled guide; the independent capsule-to-example gap retains no universal pixel target. Require deliberate breathing
space at final viewing size, not merely positive non-overlap.

Preserve all v5 rules: full upper timeline bands, lower/inter-band/bottom clearances, matching inset 'Now' anchors,
evident earlier-time separation, safe zones, readable type and whole-screen aesthetics. Recompose where needed;
do not steal clearance from another relationship. Keep implementation and encoded optical QA pending until the
current media owner supplies evidence. This spacing approval does not accept the whole private v9 programme.
Complete documentation validation and sync without waiting for media QA; do not render, upload or publish media.

## Arrowless continuous-action intervals — 9 December 2026, 21:48 HKT

Apply Ken's approved convention to *The present and the past* and comparable future series timelines that depict
an action in progress. Draw the coloured continuous-action interval as one continuous, arrowless strip. Use the
same plain round cap at BOTH ends, with matching shape and radius. Remove arrowheads from the coloured interval;
do not leave a pointed, triangular, chevron or arrow-like tip at either end. For an SVG stroke, use round line caps
with no start/end arrow markers on that interval. Keep both rounded ends visible throughout its reveal and hold.

Keep the separate thin neutral chronological axis distinct from the coloured action interval. The chronological
axis may retain its directional arrow, as in Ken's chosen example. Preserve the existing event markers and any
grammar-transfer arrows, such as a form-change or word-docking arrow. This is a timeline interval convention,
not a ban on every arrow or a requirement to change unrelated videos, accepted historical media or old releases.

Retain all v7 optical-gap rules, including breathing room ABOVE the heading, and the independent v6 tinted
contextual-capsule-to-example correction. Preserve timeline bands, matched inset 'Now' anchors, earlier-time
separation, semantic colours, readable type and safe zones. Keep the action's approved timing and meaning intact.
Inspect both coloured endpoints, the neutral axis and event markers in the current encoded entrance/reveal/hold/exit
states when media QA is performed. Record the file/hash and checked frames. Documentation approval and sync are
complete independently of implementation, encoded QA, teacher acceptance and publication; do not wait for media QA
or generate, upload or publish media as part of a documentation-only update.

## Ongoing-action speed and travel — 10 December 2026

For a walk or comparable action that remains in progress across an event, keep natural forward speed and cadence
consistent on both sides. A bell is a mid-action cue, not a reason to brake. Never use ease-out or an asymptotic
travel tail to fill narration, keep the figure on screen or exhaust the remaining track. Distance-driven poses do
not make a decelerating path natural: they can slow the gait along with travel. The teacher-reported v12 `past.js`
post-bell expression `room*age/(age+room/speed)` is a rejected design pattern for this ongoing-action use.

Before building, plan travel distance, screen scale, marker location and available track/duration together around
a natural validated gait. Record the visible safe track, figure's full pose extents, intended speed and cadence,
event time/location and remaining action duration. Ensure the whole continuing action fits at that gait, including
post-event travel and the final visible cycle. Recompose the track, scale and marker placement as a coordinated
solution rather than slowing an otherwise valid walk. Preserve the approved cue, teaching relationship, character
visibility, readable type and timeline clearances; obtain approval for changes to signed narration or timing.

Reserve genuine deceleration for an action that semantically stops, such as arriving at school. Plan that stop and
its foot placement explicitly; do not imply a stop at an unrelated event or narration/scene boundary. Keep forward
travel, stride/cadence and planted-foot support coherent through the moving phase and any genuine arrival.
Apply the encoded 1× ongoing-action QA in `qa_checklist.md`; quantitative diagnostics alone never validate the gait.
This policy update leaves implementation, media review and teacher acceptance with the media owner.

## Add or change a scene safely

1. Read the approved body script, the old/reference scene and its current cue words. Render the reference with `NO_HTML=all python3 build.py stills <SID> ...` only to identify content/timing that must survive.
2. Decide whether existing `<SID>.js`, `_level.js` or `_quiz.js` covers it. Add only scene-specific `<SID>.js`, `holds/<SID>.txt` and `assets/<SID>/` files unless an approved engine change is essential.
3. Build all DOM in `init()`. Use `cue()` to time narration-related events. Register SFX in `init()` and make the final `seek()` exit cleanly with `exitLift()`.
4. Measure actual text and icon bounds. Never let content invade Kayla, the header, panel padding or another element. Keep all text/grammar words from the approved script.
5. Run full-resolution still review at entrances, busiest state, review hold and 0.2 s before exit; then render that SID and inspect its motion sheet. Resolve page errors immediately.
6. After approval of a batched complete still gallery, render changed segments, then audio/mux and the full QA checklist.

## Concise design-system summary

- **Grid:** standard glass panel x=60, y=130, height=900; content left x=116; numbered rows at x=116/196; header zone ends around y=140. Keep at least 40 px interior padding.
- **Type:** Fredoka 600 titles (about 58 px); Nunito 800 lesson copy (38–46 px examples; 20–24 px secondary); min 20 px. Use lilac uppercase step labels and the hairline under titles.
- **Colour semantics:** yellow simple tense verbs; pink continuous verb phrases; cyan time/signal expressions; lilac structure; mint/orange PRESENT/PAST; red wrong. Do not use accent colour as decoration or over-highlight a sentence.
- **Motion:** cue on spoken words; title/label masked rises, word-by-word sentences, 0.3–0.42 s highlighter sweeps, draw-on icons, token docking. Use small glows only on the focal item. No spin, wobble or flash.
- **Sequential pedagogy:** numbered rows, a progress rail and focus dimming; restore everything to full brightness for the review hold.
- **Exit:** fade/lift lesson content before segment end; leave the final lesson frame clean enough to chain scenes.

The complete non-negotiable dimensions, palette, safe zones, timing values and scene-builder QA live in **`proto/DESIGN.md`**. Read it rather than duplicating/reinterpreting the system.

## Icons and illustration sources (all MIT, free for colleagues)

`proto/icons.js` is generated by `scripts/build_icons.py` from `design/phosphor/` (Phosphor Icons core v2.1.1
duotone), `design/phosphor_bold/` (bold) and `design/fluent_shark.svg` (Microsoft Fluent Emoji Flat); notices are in
`design/ICON_LICENCES.md`. `publish_assets.sh` and `init_project.sh` carry all of these; a project without `icons.js`
cannot load any scene. Scenes call `icon(name,…)` for line icons and `badge(name,…)` for prominent filled badges;
`ART.shark` is a full illustration. Pick the most literal icon (lightbulb = think/opinion, brain = using your brain,
key = have/own, fork-knife = eating, film-slate = inside a film, globe-hemisphere-west = real world,
book-open-text = story, crown/heart = story details). Never hand-draw icons in SVG paths or use thin outline icons for
an element the viewer must notice: use `badge()`. For a new icon, add the Phosphor SVGs to `design/phosphor*/`, rerun
`build_icons.py`, then check the icon at full resolution.

## Colour-safe HTML-to-MP4 encoding and HyperFrames option — 10–13 December 2026

### Lossless sRGB PNG → limited-range BT.709 (mandatory)
- Never feed Chromium JPEG screenshots (full-range BT.601 YUV) directly into FFmpeg while tagging `-colorspace bt709`.
  That mismatch shifts Kayla's hair, skin and UI swatches at scene joins (diagnosed and fixed in private v25).
- Capture **lossless sRGB PNG** frames and convert colour matrix explicitly in FFmpeg:
  `-vf "scale=in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv`.
- Reference implementation: `v25/engine/native_colour_safe.py` (archived in the reusable starter pack).

### HyperFrames fresh-start path (13 December 2026)
- For fresh builds from scratch — especially to unify intro, body and outro in one cohesive look with stronger kinetic
  typography and visualisations — HeyGen's open-source **HyperFrames** (`https://hyperframes.heygen.com/`) may be used
  as the deterministic HTML/CSS/JS-to-MP4/WebM renderer alongside Node.js, Chromium and FFmpeg.
- Reuse the canonical Kayla assets: 6-frame lip-sync RGBA sprites (`kayla_smile_*`, `kayla_blink_*`), expression sheets,
  transparent K S Lo English logo, Nunito/Fredoka fonts, music (`theme.wav`, `study_bed.wav`), SFX (including
  `countdown_tick.wav` and the v24 approved 0.70 s `ding.wav`), and MIT Phosphor/Fluent icon catalogue.
- All standing pedagogy, pronunciation (`I–N–G`), audio (−16 LUFS, black/silent ending) and visual QA gates apply unchanged.

### Visual and quiz preferences confirmed in v20–v25
- **Transparent illustrations over generic small icons:** where a visual prop helps teach a scene (e.g. stories vs plot
  summaries), prefer a clean generated illustration with a transparent background that blends naturally with the canvas
  rather than generic-looking small icons.
- **Quiz layout & audio:** use numbered question headings (`Question 1`, etc.), place Kayla enlarged with lip-sync at
  bottom-right, place the countdown timer at top-right in the question row, accompany 3–2–1 with `countdown_tick.wav`,
  and follow with the single clean bell `ding.wav` when time is up.
- **Plus-formula spelling:** when showing an addition formula with `+`, omit the hyphen before the suffix (e.g. `watch + es`,
  not `watch + -es`), highlight `es`, and have Kayla explain aloud that we add `-es`.
