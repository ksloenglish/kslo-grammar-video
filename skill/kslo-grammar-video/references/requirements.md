# Kayla's Grammar Lab: standing requirements

Treat these as **acceptance criteria** for every new video unless Mr Kum explicitly changes a rule. For the December rebuild of *The present and the past*, apply the [dated handover](present_and_past_rebuild_2026-12.md) before the historical body templates. The finished October reference video is *Kayla's Grammar Lab — The present and the past* (5:19.6). Use British English, British spelling and British single-quotation-mark punctuation throughout.

## Audience, series and title

| ID | Requirement / pass condition |
|---|---|
| A1 | Make 1920×1080, 16:9, 30 fps videos for Hong Kong secondary students of HKMA K S Lo College. Address them on screen and in speech as **'K S Lo students'**. |
| A2 | Present Kayla as an upbeat, friendly **grammar study buddy**, not a formal teacher. Make the work polished, teenage-appropriate and self-contained. |
| A3 | Use **'Kayla's Grammar Lab'** plus the teacher's **unit title only** (for example, *The present and the past*). Never show a unit, episode or form number; do not infer one. This keeps the series future-proof. |
| A4 | Make one concise video per grammar unit. Aim for roughly **4–5 minutes**, but do not rush teaching to force a five-minute limit. A video may exceed five minutes where reading/review time requires it; the October reference video is 5:19.6. The 9 December rebuild of that topic has an explicit 5:00 maximum, including reading holds and the outro. |
| A5 | Base grammar content on the teacher's supplied pages and an approved body script. Retain correct textbook terms and examples unless the teacher approves a change. Do not try to include every example. |

## Kayla, voice and branding

| ID | Requirement / pass condition |
|---|---|
| K1 | Use approved **Design A, 'Neon Pop'**: the original trendy VTuber-style study buddy. Use the supplied cut-out avatar/sprites; never substitute another character or regenerate her casually. |
| K2 | Keep Kayla as a cut-out, with **no box or facecam frame**. Use the standard, small or large layout as the scene needs; match her scale on adjacent shots; resize, reposition or omit her cut-out when the teaching needs more room. She may still narrate off screen. |
| K3 | Use **Laomedeia**, `en-GB`, at the approved natural pitch (no pitch lift). Use the exact styles and pronunciation/verification procedure in `voice_and_audio.md`. |
| K4 | When explicitly naming the `-ing` label in any new or explicitly revised grammar video, say three distinct English letter names **I–N–G** /aɪ ɛn dʒiː/, never one-syllable /ɪŋ/ (Ken, 10 December 2026, 07:20:28 HKT). Keep whole words such as 'walking' natural, canonical `-ing` in approved display/caption text and the shared sentence unchanged. Do not extend the rule to `-ed`, rewrite old records or alter older publications. Apply the TTS-only bounded map and current final-mix listening gate in `voice_and_audio.md` / `qa_checklist.md`; supersede the earlier v17 one-syllable treatment. |
| B1 | Show the white K S Lo English logo at the opening, in the body header and on the end card. Preserve the transparent logo: **never add a glow, plate, fill, backing or box behind it**. Put it against the dark/vivid series background. |
| B2 | In the body header, set the logo to the **same height as the divider** (reference: y=30–88, 58 px high). Do not make a smaller arbitrary logo. |
| B3 | Use the title lock-up without a unit-number pill. Use a Kayla name tag in the opening: 'KAYLA' / 'your grammar study buddy'. Do not repeat the role above her in body scenes. |

## Mandatory running order

Use this order, adapting the number of levels and the point of the one reusable transition to the approved script:

1. **L0 logo opening** — logo, series title and unit title; music sting.
2. **L1 reusable intro clip** — Kayla greeting K S Lo students, with the on-screen title/overview.
3. **Topic introduction** — after the reusable welcome, introduce one easy-to-follow idea. Use an original short example, a familiar action or a minimal contrast that Kayla explains as it appears. The book guides the grammar, not the opening wording. A puzzle or later callback is optional; do not display unaddressed passages.
4. **Overview map** — show the unit's system/map before its levels where suitable.
5. **Levels** — level card then the approved form/use/explanation scenes for each real grammar point.
6. **T reusable transition clip** — normally between the two broad halves of the lesson.
7. **Quiz** — question, three-second 3–2–1 countdown, then answer/explanation.
8. **Narrated screenshot recap** — use one sheet only if it reads comfortably. Otherwise group by grammar point and show the sheets one by one. Kayla briefly restates each sheet's main point while it is visible. Hold each finished sheet still at full brightness for reading and a screenshot; do not shrink the type, speed up the voice or make students pause to get the explanation.
9. **L3 reusable outro clip** — card lists only the unit's actual grammar points.
10. **L4 end card** — fade fully to black and to silence; hold black/silence before EOF.

Use only reusable generic library clips for a normal topic. Their spoken lines never name a unit or number; show the topic only in on-screen text.

## Visual and motion system

| ID | Requirement / pass condition |
|---|---|
| V1 | Default body style and October reference: **Style A, 'Neon Stream'** (use approved Editorial Type B instead for the December rebuild): midnight-violet field; Fredoka display type and Nunito body type; yellow = simple tense verbs, pink = continuous verb phrases, cyan = time/signal words, lilac = structural labels, mint/orange = PRESENT/PAST tags, mint tick/red cross = correct/wrong. |
| V2 | Use the **design-led HTML/SVG/CSS layer** for lesson graphics. The first PIL/PowerPoint-like lesson treatment is **superseded**; use it only through `NO_HTML` for comparison/debugging, not for a new production scene. Keep L0, L1, T, L3 and L4 as the library/base scenes unless a replacement is approved. |
| V3 | Make motion serve an explanation: cue visual events to the narration; use diagrams, timelines, formula tokens, comparison pairs and maps rather than decorative bullets. Use masked rises, word reveals, highlighter sweeps and restrained draw-on icons. No spins, wobbles, flashing, clip-art, emoji, rainbow gradients or WordArt. |
| V4 | Draw arrows, ticks, crosses and numbered circles as SVG/shapes, not unsupported Unicode glyphs. Run glyph coverage checks for all visible strings. |
| V5 | Use anti-aliased shapes. Teach the form and identify each use by meaning; do not use the 'Give me five' hand, slogan or finger-count. The old signed-distance-field hand is retained only for reproducing the historical build. |
| V6 | Make every focal signal **solid and prominent**: the hook/recap question mark is the yellow `qToken()` disc (bold navy '?', glow, gentle wobble) that hands over to the mint tick disc in the same spot; never a thin outline icon. Use literal, decent icons from the MIT catalogue as filled `badge()`s (Phosphor v2.1.1, Fluent Emoji shark); never hand-drawn SVG paths for a featured object (the clapperboard and shark were rejected). |
| V7 | Review the actual illustrated body and its action: coherent neck, shoulders and connected limbs; credible ground/foot contact; plausible forward gait and knee/pedal cycle. Inspect the current encoded motion at normal speed, at final display size and enlarged. Pixel differences or optical flow prove movement only, never anatomical or gait quality. See `qa_checklist.md`. |
| V8 | Keep comparable ongoing actions at consistent natural speed and cadence across a mid-action event. Do not ease out after a bell, to fill narration or to fit the screen. Plan travel distance, screen scale, marker location and available track/duration together around a natural validated gait; preserve cue and visibility. Reserve genuine deceleration for a semantic stop, such as school arrival. Apply the [ongoing-action design rule](engine_and_design.md#ongoing-action-speed-and-travel--10-december-2026) and actual encoded 1× QA on both sides, the reported time and the action's end, at normal display size and enlarged. Quantitative velocity/cadence and planted-foot support checks supplement playback, never replace it. |

## Layout, clarity and reading time

| ID | Requirement / pass condition |
|---|---|
| L1 | Follow the design grid. Standard panel: x=60 to 1170, y=130 to 1030; small: right edge 1400; large: teaching content x=90–760 because Kayla occupies the right. Keep content below the header zone and at least 40 px inside panel edges. |
| L2 | Use one left alignment system. Align **visible ink**, not nominal Pillow/CSS boxes. Lines that belong together must align exactly; audit near-misses. |
| L3 | Give text, labels and icons breathing space. Do not crowd panel edges, icon/card edges, the bottom of a panel, each other, or Kayla. Use at least 20 px type and no clipped/overflowing text. |
| L4 | Vertically and optically centre text in every pill, chip, badge, circle and answer container, including narrow digits such as '1'. Centre single glyphs by **ink box** with `inkGlyph()` (60 % optical mass correction); verify in the rendered PNG. |
| L5 | Assume viewers have **not read the grammar book**. Add short context labels for source material, signal-word chip rows and diagrams. Use meaning-based labels such as 'completed event' and 'action in progress'; replace the old 'LONG = past continuous / SHORT = simple past' shorthand. Explain any retained non-obvious coding, but do not use labels as a substitute for the spoken teaching link below. |
| L6 | Highlight **only the intended grammar words**. Highlight/underline inflectional suffixes only where directly taught by the current grammar point (Ken's 21:50:33 HKT correction, 9 December). Keep the plural `-s` in 'Two actions at the same time' plain; mark 'plays', 'walked' or 'walking' only where their endings are taught. Headings, labels, incidental examples and quiz instructions are plain by default. A future noun-plural lesson may emphasise the plural suffix it teaches. Preserve word-level colour meaning; do not highlight an entire sentence. Supersede the earlier blanket all-suffix instruction. |
| L7 | Use a solid drawn blank line in every quiz; never underscores, dashes or a broken underline. Keep the answer on the measured baseline above the line and keep the countdown clear of multi-line question text. |
| L8 | For a sequential 3+ row scene, use numbered rows/progress rail and focus dimming. When the next row begins, fade earlier rows; after the voice ends, restore all rows (review begins at `voice_end + 0.35 s`, restore for 0.6 s), then hold full brightness for 2.5 s. Request this as a **3.9 s post-voice hold**. |
| L9 | Give any final readable item at least **1.5 s** after it appears. Give level cards a **1.2 s** hold. Do not cut a scene until the student has had time to read tips, labels, chips and recap content. |
| L10 | **Use the free space.** A lone short example in a mostly empty panel is scaled up to fill the band (e.g. 'She plays.' at 132 px). Quiz: 168 px countdown timer disc with running yellow arc; answer pills 86 px with 54 px text; tags 54 px. |
| L11 | Compound formula chips (`verb`+`-ing`, `was/were`+`verb-ing`) **dock with no gap**, placed by measured width minus the shared border, never by fixed x. Related icons, labels and chips in a column share one centred axis; card text has ≥ 30 px visible-ink padding. |
| L12 | **Prefer one-line complete examples.** Use the full available safe width at a comfortable normal reading size. Reflow, move or resize competing diagrams/art before breaking the sentence; never shrink type to force it onto one line. Wrap only when necessary, at a meaning boundary, after native-render measurement with the actual loaded font and final highlights/punctuation. Verify the result in a full-resolution encoded frame. |
| L13 | Put a remark introducing the main example (e.g. 'Two actions at the same time') on a subtly tinted **content-width** background with fully rounded ends, dark legible text and inset padding. Leave clear space before the example. Keep the sentence unboxed; do not decorate ordinary timeline labels or unrelated elements. |
| L14 | Preserve a pedagogically relevant primary whole-verb/phrase underline. Replace its directly taught nested suffix's second underline with contrasting fill limited to that suffix. Keep independent taught suffix marks without a parent underline; remove incidental emphasis under L6. Never add a double underline. Check readability and every reveal state. |
| L15 | Give each timeline its own band with space below its lowest visible content, including labels, notes and brackets. Target roughly ≥48 px between bands and ≥64 px to the screen bottom at 1080p where practical. Measure actual visible bounds, including in-between entrance poses, per `engine_and_design.md`; record exceptions and inspect the encoded result. |
| L16 | Treat **aesthetics as an acceptance criterion**: balanced screen space, readable hierarchy, deliberate alignment and breathing space must look polished at final viewing size. A collision-free frame alone does not pass. |
| L17 | Leave a full clear horizontal band across each timeline's occupied width above its highest actual figure/mark. Measure to the preceding sentence's lowest visible ink, including its underline or other emphasis. Preserve space below the last ink and the existing between-band/bottom clearances; recompose instead of transferring crowding downward. See the measurement procedure in `engine_and_design.md`. |
| L18 | For paired timelines comparing the same present anchor, use **'Now'** with matching case, font, weight and size; align both markers on one shared guide inset from the right safe edge. Keep earlier event marks and time labels visibly separated from the Now marker/label, with an evident horizontal gap at viewing size. Choose and record composition-specific spacing; do not force one anchor coordinate or pixel gap onto all layouts. |
| L19 | Calibrate comparable first-body-content layouts to the padding above 'Simple past · Finished' in private v9 (2.12008 s), explicitly including 'Today · In progress now' (9.518316 s), approved by Ken on 10 December 2026, 03:05 HKT. At 1920×1080, header last row y105, paper first row y106 and heading first visible row y147 leave **41 clear rows**. Measure to the first foreground heading's physical visible top, including highlights, or the first context pill's exterior when the title is in the mast. Scale the guide proportionally at other resolutions. Do not substitute font-box padding, capsule inset padding or capsule-to-example spacing; do not impose it on unrelated hero/title or ruled compositions. Preserve L13 and L15–L18, lower heading gaps, safe zones and readable type. Use the [design measurement](engine_and_design.md#first-body-content-and-contextual-example-optical-gaps--guide-approved-10-december-2026-0305-hkt) and the separate QA gates. |

## Lesson integrity, recap and end

- Keep the approved sequence, wording and timing relationship between speech and teaching content. A layout/motion redesign must not silently add, remove or rewrite teaching content.
- After a timeline or similar explanatory visual presents a concept, have Kayla state naturally what the visible event/relationship means, why the named grammatical form fits, and how it appears in the actual example. On a contrast, name each relevant form: 'bell rang' presents a completed event in the simple past; 'was walking' presents an action in progress in the past continuous. Explain their relationship at the depicted past moment.
- Base tense choice on meaning and viewpoint, not a universal 'short = simple / long = continuous' rule or the presence of `when`/`while`. A completed event can last a long time; an action in progress can be brief. Explain connectors through the actual clause relationship rather than letting them determine tense.
- Coordinate the concept reveal, spoken explanation and a separate silent reading hold (sound bed may continue). Do not expect inference from a label or a longer hold. Explain teaching content, not decorative art or physical axes; avoid repeated wording and new panels of explanatory text. Keep each required recap takeaway without repeating every earlier visual explanation. Audit these links at script approval and listen to the actual final audio per `qa_checklist.md`.
- Use **real grammar points** from the source pages in level names, header chips, quiz grammar tags, cheat-sheet headings, outro chips and YouTube chapters. 'Tense Map', 'Give me five', 'No -ing Zone', 'Plot twist' and 'Boss quiz' are **teaching devices**, not recap subjects.
- Make an outro card list only the unit's genuine grammar points. Never list devices as though they were grammar points.
- End with a full fade to black **and silence**. In the reference engine, the end fade runs from L4+4.5 to L4+5.4 s, then holds black/silent to the end; preserve an equivalent verified ending.

## Captions and YouTube text

| Deliverable | Acceptance criterion |
|---|---|
| Captions | Deliver two separate SRTs: English and `zh-HK`. Chinese must be **Traditional, Hong Kong standard written Chinese (書面語)**, not Cantonese. Retain English example sentences in English within the Chinese track. English captions match the approved spoken script and both tracks have identical cue timings. Do not burn captions into the picture. |
| YouTube text | Deliver a title, description, chapters and tags automatically with the video. Title format: `<unit title> \| Kayla's Grammar Lab \| K S Lo English`. In the description, greet K S Lo students; list the real grammar points, quiz and cheat sheet; use final timeline chapter times; state English and Traditional Chinese captions; include suitable hashtags/tags. Never mention AI, Manus or 'generated'. Regenerate after a title, content or timing change. |
| Upload labels | Use **English (United Kingdom)** and **Chinese (Hong Kong)** (or Chinese Traditional, if YouTube requires it). Do not upload/publish without a separate instruction. |

## Superseded decisions (do not revive)

- **Four short episodes:** superseded by one video per grammar unit. An under-five-minute ceiling is not a series-wide rule; Ken explicitly reinstated a 5:00 maximum for the December rebuild on 9 December.
- **Old PIL/PowerPoint-like body graphics**: superseded by the approved design-led HTML motion system.
- **A generic outro recap of lesson devices**: superseded by real grammar-point-only recaps.
- **Any unit/S2/episode number in titles or speech**: superseded by title-only future-proofing.
- **A framed/minimised facecam Kayla**: superseded by the adaptive cut-out avatar.
