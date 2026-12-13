# The present and the past: December production index

As of **9 December 2026, 19:31 HKT**, the 9:11 illustrated programme remains a private review copy. B · Editorial Type v3, the separate horizontal sweep, and all five numbered transitions in the recoloured v2 comparison are approved prototypes. The shortened script is approved; isolated short03 visual revision 3 is **private WIP** after rejection of the v2 walker/cyclist. **No shortened programme has been accepted or released.**

Start with the [decision chronology](NOTES.md), the [current teaching and design brief](../../../skill/kslo-grammar-video/references/present_and_past_rebuild_2026-12.md) and the [authored recovery recipes](recipes/README.md). The [October release `present-and-past-v1`](https://github.com/ksloenglish/kslo-grammar-video/releases/tag/present-and-past-v1) is a different 319.6-second programme. Do not reinterpret that public tag as December v1, or the October engine as a December checkpoint.

## Private production sources

Paths in code below are relative to the owner’s `kslo_grammar/` working directory, **not** to this public checkout. The [checksum inventory](SHA256SUMS.txt) identifies the exact archived material. Public records and recipes do not contain or grant download access to private binaries. For a new workspace, recover the two December ZIPs and final programme from the owner or originating task; verify checksums before restoring into a fresh directory.

| What to recover | Controlling source or evidence |
|---|---|
| Source pages and Word | The original book covers the present and past, pp. 52–54 (the unit number is not a video title). The December 34-row Word snapshot is `fullrender_01/active/source/approved.docx`. It is the original illustrated build input, not approval for a five-minute rewrite. |
| Original 8 December gallery build | `recovery/December_illustrated_gallery_v2_20261208_195334_HKT.zip`: 449 entries rooted at `production_dec08_v2/`. Prefer this to the partial loose directory. Restore the contents of its top-level folder as `fullrender_01/active/`. Art, selected voice takes and original gallery staging are in that archive. |
| December review build override | `recovery/December_illustrated_render_v1_private_supplement.zip`: follow `SUPPLEMENT_INDEX.json`; overlay the recorded `active/` changes only after restoring the base. The final MP4 is separate. Both recovery archives passed CRC checks. Never overlay an accepted baseline in place. |
| Script, voice and timeline | `fullrender_01/active/source/{scenes.json,captions_bilingual.json,VISUAL_SUPERSESSION.md}`, `active/qa/{timeline.json,voice_alignment.json}`, `active/voice/{teaching_log.md,quiz_recap_log.md}` (the last two groups are under `fullrender_01/`). `edit_positive_examples.py` and `qa/voice_cuts.json` under `fullrender_01/` document the three positive-only edits. Keep their original audio takes. |
| Gallery versions | `production_dec08/review/Kayla_key_stills.pdf` is the earlier gallery. `production_dec08_v2/review/{Kayla_key_stills.pdf,Kayla_full_resolution_stills.zip}` is the revised gallery. The 22:23 approval applied only to that version. |
| Picture and sound | `fullrender_01/picture/README.md` and `picture/run_02/picture.mp4` document the reviewed colour-corrected picture; do not use `run_01`. Final sound is `fullrender_01/audio/final/mix.m4a`; see `audio/FINAL_AUDIO_QA.md`. `audio/final/{mix_transcription_20261208_144012.json,asr_local.json}` and `qa/phonetic_coda/` record the mixed-audio checks. |
| December review delivery | `fullrender_01/output/`: `Kaylas_Grammar_Lab_The_present_and_the_past_v1.mp4`, matching `.en.srt` and `.zh-HK.srt`, `YouTube_text_v1.md`, `Revised_examples_v1.jpg`. `fullrender_01/qa/{FINAL_QA.md,delivery_evidence.json}` identifies the verified streams, caption timings and comparisons. Keep the file set versioned. |

## Accepted previews and their predecessors

All following paths are under private `style_choices_20261209/`. Their SHA-256 values are in [the inventory](SHA256SUMS.txt). For a colleague without these files, use the **text-only** [recipes](recipes/README.md) and the decision chronology; do not substitute a similar-looking effect and call it accepted.

| Status | Location and purpose |
|---|---|
| Comparison, then superseded B v2 | `output/Kayla_three_motion_styles.mp4` compares A/B/C. `editorial_v2/output/Kayla_Editorial_Type_v2.mp4` fixes right-column ownership but precedes the spacing correction. |
| **Accepted B v3** | `editorial_v3/output/Kayla_Editorial_Type_v3.mp4`; `editorial_v3/{B.html,stage.html,render.py,internal/final_QA.json}`. The approved note sits under ‘She plays.’ with 101 px clear below its ink. |
| **Accepted horizontal sweep** | `transition_01/output/Editorial_section_transition_v1.mp4`; recipe and evidence in `transition_01/{stage.html,storyboard.md,internal/final_QA.json}`. Separate from the generic Kayla transition clip. |
| Numbered v1, palette superseded | `numbered_WCcL67LS88Q/output/Kayla_numbered_styles_9_8_6_5_4.mp4`; `build.py`, `stage.html`, `source/ids.json` and `internal/final_QA.json` under the numbered directory. |
| **Accepted numbered v2** | `numbered_WCcL67LS88Q/palette_v2/output/Kayla_transitions_v2.mp4`; `palette_v2/{recolour.py,verify.py,internal/QA.json}` under the numbered directory. The five effects are accepted as shown; no full-lesson placement is approved. |
| Rejected or not selected | `transitions_variety_v1/` and `reference_hPRcH-62O10/{sample,five}/`; see [NOTES](NOTES.md) for each distinct verdict. Keep only as history. |

## Recovery limitations and next approval

The historical `active/qa/speech_timing_log.md` was not in the working tree or base ZIP. Use the measured timeline, voice alignment and take logs instead. There was no separate all-in-one 9 December archive; the original v3 picture-only intermediate was absent while its final MP4 and layout sources were present. The numbered v1 mux uses a pre-existing private `internal/bed.wav`; the numbered v2 verification originally used an external attachment as its comparator. Use the inventoried v1 as the baseline and check its hash. Recipes preserve design decisions, not a promise of byte-identical reconstruction without the original inputs.

Neither unaccepted lessons nor third-party overlays or derived reels are distributed here. Locate the original templates via [Spidy Intro’s page](https://spidyintro.blogspot.com/2021/07/top-10-smooth-transitions-effects-green.html) and [creator folder](https://drive.google.com/drive/folders/1zQblJyayS02mIf4r9Eql12pghk7kf-ce); establish applicable rights before public use. The repo’s icon licences cover the icon catalogue only.

Next working state: finish and review the **private isolated visual revision 3**, preserving the signed shortened script and delivered v2. Apply the one-line/capsule principles and topic-only monochrome timeline figures in the [handover](../../../skill/kslo-grammar-video/references/present_and_past_rebuild_2026-12.md). Seek current visual approval before a full lesson render. The whole programme must fit in five minutes; all five questions are spoken, in teaching order. Check all scenes for erroneous auxiliary + bare forms, including partial animation frames. No media release or upload forms part of this records update.

**Latest private review record (9 December 2026, 20:11 HKT):** timeline excerpt v3 and its normal-speed travelling close-ups are now available for teacher review; see [production notes](NOTES.md). The previous “finish revision 3” instruction is superseded for this excerpt. No public media, new release or full-render approval.

**Latest revision request (9 December 2026, 20:16 HKT):** the private v3 annotation at 16.20 seconds requests a
contrasting fill highlight for nested suffix emphasis and more space below each timeline's visible content. Delivered
v3 is preserved; isolated short04 revision 4 is **private WIP**, with implementation, encoded QA and teacher visual
approval pending as separate gates. Apply the reusable rules in the [skill handover](../../../skill/kslo-grammar-video/references/present_and_past_rebuild_2026-12.md)
and [QA checklist](../../../skill/kslo-grammar-video/references/qa_checklist.md). This text-only update publishes no review
media and grants no full-render or release permission; project settings remain unchanged.

**Current private review (9 December 2026, 20:25 HKT):** the requested corrections are implemented in version 4 of the 37.133-second excerpt. The v3 baseline remains intact. See [the dated production note](NOTES.md) for verification and recovery hashes. No full programme or review media are published; teacher approval remains outstanding.

**Latest revision request (9 December 2026, 20:50 HKT):** Ken requested more space above the timelines, matching 'Now'
typography, both Now anchors moved left and greater separation from '8:00 yesterday' on the second timeline. Aesthetics
is now an explicit standing acceptance criterion. Delivered v4 and earlier versions are protected; isolated short05
revision 5 is **private WIP**. Apply the full upper/lower visible-ink bands, shared inset anchors and evident horizontal
gap checks in the [skill handover](../../../skill/kslo-grammar-video/references/present_and_past_rebuild_2026-12.md).
Implementation, current encoded optical QA and teacher review remain separate gates; no review media, full render,
acceptance or release is part of this documentation update.

**Current private review, 9 December 2026 at 21:11 HKT:** revision 5 has been checked and is available for teacher review. The [dated production note](NOTES.md) indexes the exact private deliverable and annotated moment. This is not an accepted full programme or a media release.

**Current private review, 9 December 2026 at 21:32 HKT:** version 6 corrects the two optical gaps confirmed by the teacher. See the [production note](NOTES.md) for the recovery fingerprint and measured changes. No full programme, public review media or release.

**Private correction, 9 December 2026 at 21:46 HKT:** version 7 supersedes v6 for review. The first annotation means more space above the heading, from the dark masthead, not below it. The separate tinted-label spacing remains. [Verified review record](NOTES.md).

## 9 December 2026, 21:48–22:02 HKT — private timeline reviews 8 and 9

Revision 8 removed the three extra red interval arrowheads and verified plain round caps on all five continuous tracks. The grey chronological axis keeps its directional tip. Its 37.133 s preview (`72047f96ebd9bd6d4bfc403d24cec4b89d9c6a53fb92e067a822e1cbf98fe465`) was superseded before delivery.

Revision 9 limits suffix emphasis to the grammar point directly taught. The plural ending of ‘actions’ in the overlap label is plain; the two model past-continuous phrases retain their -ing emphasis. Check fixed plates, quiz, recaps, transitions and diagrams under the same rule. The shared skill was synchronised in public `3f0880a5` and private `e1e57baf`. The verified private review excerpt is `short09/review/Kayla_timelines_in_motion_v9.mp4`, SHA-256 `c7c3e8f4247daecf3af68a67ac3ac648eefc598c56441f1d1db6ecccaa639d4e` (1080p30, 1,114 frames). No full programme, release or acceptance; private media remains with the originating task. Current local records: `short09/records/production_index.json`, `short09/records/revision9/v8_to_v9.patch`, `short09/qa/v9/`.

## 10 December 2026 — first-content spacing, private review 10

Use the 41 clear rows from the dark mast to the first body heading or first contextual capsule in a direct-to-paper layout (1080p). The source of truth is the unchanged v9 ‘Simple past · Finished’ frame at 2.12008 s. In v10 ‘Today · In progress now’ at 9.518316 s and ‘When and while’ match it. The 64 px mast-to-rule family has its own deliberate spacing. Private review: `short10/review/Kayla_timelines_in_motion_v10.mp4` (37.133333 s; SHA-256 `229882584bfe1bf8fff26da3069a3f271c9b8d360cb7eb83f8987dcfee8ec6bd`). Private records: `short10/records/production_index.json`; source recipe `short10/records/revision10/v9_to_v10.patch`. Earlier media preserved; no full programme, media release or acceptance.

## 10 December 2026 — reading time for the finished journey, private review 11

After ‘The trip is over’, the walker stays at the school with ‘Yesterday’, ‘Finished’ and ‘Now’ visible for one additional second. This is specific to the example, not a change to other reading holds. Preview frames 116–145 are the extra second. The next shot begins at frame 146 (4.866667 s). In the full lesson, ‘Walk is regular’ and subsequent cues come one second later. The measured programme is 4:48.833; no full programme was rendered.

Private review: `short11/review/Kayla_timelines_in_motion_v11.mp4` (1,144 frames at 30 fps; SHA-256 `22aa9d1f5d39a21b003d20edcf9f06eabd417e31895deaf0c00955310a8e4763`). Native scene, export, reconstructed voice and both fresh transcripts were checked against v10. The complete local evidence is indexed in `short11/records/production_index.json`; the reproducible timing operation is `short11/tools/finished_reading_hold.py`. Teacher review is pending. No private review media or release captions are published here.

## 10 December 2026 — spoken reasons for grammar choices

Two annotations on the private v11 excerpt (3.759521 s and 22.147291 s) prompted a narration amendment. The stopped walk must support a spoken explanation of the simple past; the bell event must be distinguished aloud from the walk in progress. Apply the same principle to comparable teaching visuals, not decorative objects. The draft is indexed privately under `short12/records/production_index.json`. V11 remains the latest rendered excerpt. No amended narration has been approved or recorded, and no full programme has been rendered.

## 10 December 2026 — private narration and timeline review 12

The seven amended passages were approved for recording at 03:52 HKT. This supersedes the proposal status above. The chaptered recording is `short12/review/Kayla_approved_narration_v12.m4a` (1:38.687; SHA-256 `fe3144d859c54ef96a05dbb044901c2490d7e7e0c30330f3aeebd6316ae2a717`). The private timeline preview is `short12/review/Kayla_timelines_in_motion_v12.mp4` (54.067 s; SHA-256 `7c18850459ab0ee83aefb2c3e209ed84d8ca01fb8a33aa86d00293e58072355f`). Its English and written Hong Kong Chinese subtitle tracks each contain 14 cues. No review media are hosted here.

The measured 22-scene lesson schedule is 4:59.733. No full lesson has been rendered. `short12/records/production_index.json` indexes current audio, native pictures, timing and checks. For scene 02, use the new prepared WAV with the native picture; the old plate’s baked audio is obsolete. Teacher review, visual approval before the full render and later release acceptance remain separate.

## 10 December 2026 — steady walking through the bell, private review 13

The teacher reported an unnatural slowdown at 30.515524 s in v12. Private v13 moves the bell earlier along the drawn track, not earlier in the narration. The walker crosses the marker at 26.587 s and continues at the same cadence until the diagram changes. The earlier arrival at school remains a genuine stop. Private file: `short13/review/Kayla_timelines_in_motion_v13.mp4`, SHA-256 `3170cff1f8ed5caf9e524757a400cd20dce4e1be84e38d1973e2c076a53c4b65`, 1,622 frames (54.067 s). Recover v12 unchanged materials and apply `short13/web/past.js` for the current bell scene. Timing, five-minute programme schedule, private preview captions and narration are unchanged. The school’s complete programme and media publication remain pending. See `short13/records/production_index.json` for local evidence.

## 10 December 2026 — bell placement in private review 14

At 34.372803 s of v13 the teacher asked to move ‘bell rang’ towards the middle of the screen. Private v14 places the icon, event dot and label together at screen x930, near the middle of the 1920 px frame. The earlier leftward arrangement is superseded for this diagram only. The crossing still occurs during the spoken example, without changing stride cadence or narration. The private 54.067-second review is `short14/review/Kayla_timelines_in_motion_v14.mp4` (SHA-256 `b75e662b1d0f7c9e49efbc669ed31c186a62aef14907cc0683c7a56d7afedcf5`). See `short14/records/production_index.json` for the checked frame, captions and source. No full lesson has been rendered or published. Teacher acceptance is pending.

## 10 December 2026 — balanced bell timeline, private review 15

At 29.935877 s of v14, the bell had been centred on the screen but not on its coloured walking strip. Private v15 removes the separate ‘walking’ label from the first timeline only. The painted strip runs equally far on either side of the bell at x960 in the 1920 px picture. The walker crosses on the original spoken cue at 26.587 s and keeps the same stride through the explanation. The example sentence and the later two-action diagram are unchanged.

Private preview: `short15/review/Kayla_timelines_in_motion_v15.mp4`, 1,622 frames (54.067 s), SHA-256 `645910a8a0a442fd4d2bfae2aebd2c733f1e9afd7a77770e81870e5b2ba0ab13`. See `short15/records/production_index.json` for the verified footage, frame 898, bilingual captions and implementation. This supersedes v14 for review, not for release. No full five-minute programme has been rendered. Teacher acceptance is pending.

## 10 December 2026 — larger walker and shorter interval, private review 16

At 29.700485 s of v15, Ken requested the scale of the previous walker, less colour on the timeline and an earlier start. V16 matches the 116 px walker from the preceding past-continuous example. The red path is 1,470 px wide and still centred on the bell. The first audible mention introduces the marker. The figure crosses it on the second ‘bell’ in ‘The bell rang once’ (32.487 s), then keeps walking until the diagram changes. The narration was not retimed.

The 54.067 s private review is `short16/review/Kayla_timelines_in_motion_v16.mp4`, SHA-256 `1b57ebe6f2c11e84eafe12ee90024282ebbe1ae545c4a62d9c39756257e3a1ba`. The private `short16/records/production_index.json` identifies frame 891, the route calculation, motion and foot-contact checks, and bilingual captions. The shortened full lesson has not been rendered. Teacher acceptance remains pending.

## Private v17: the shared continuous form

The past-only written formula was removed. The replacement is spoken while both examples and timelines remain visible: ‘Both use a form of *be* before the *-ing* form.’ The v16 bell animation is unchanged. For private review: `short17/review/Kayla_approved_line_v17.wav` and `short17/review/Kayla_timelines_in_motion_v17.mp4` (54.067 s; SHA-256 `e14bebe68da65d06009826898e4b871d46ec4af3e77216f2e9ce670e4f68b2cb`). See `short17/qa/v17/final_guard_verified/QA.md`. A slight click at about 22.4 s remains for the teacher to judge. No teacher acceptance, new full-length render or media publication.

## Private v18: naming the -ing form

On 10 December 2026 Ken superseded the v17 single-syllable pronunciation. When naming the written ending, Kayla now says the three letter names I–N–G. The verified revision is `short18/review/Kayla_timelines_in_motion_v18.mp4` (SHA-256 `51e7c1169bb85851a20d36c71d9aa38e9b8fa93451a054d3a9e039a90ca73776`). The private recording, matching English and zh-HK captions and QA are indexed in `short18/records/production_index.json`. Private review only; no full-programme render or release.

10 December 2026, 07:43 HKT — The teacher accepted the v18 I–N–G take. Preserve the selected recording (`Kayla_ING_line_v18.wav`, SHA-256 `7cf0087fff0e4f609ac94f2b993b237b28c5be8195b8d3147fea26b5498aa1c9`) when continuing from private v18. The lesson as a whole has not been accepted or released.

## Private v19–v24: quiz layout, countdown ticks and single bell ding

Across private reviews v19–v24 (10 December 2026), Ken refined the quiz presentation and section hand-off: enlarged lip-synced Kayla at bottom-right, countdown timer at top-right in the question row, `watch + es` formula without a hyphen after `+`, highlighted `es` with spoken `-es` explanation, 3–2–1 ticks (`audio/sfx/countdown_tick.wav`, SHA-256 `deec60c619df81e085fbe3ee00c2c8abc7015ed6be5251c3287ea7dcf03bfc23`), a single 0.70 s bell ding (`audio/sfx/ding.wav`, SHA-256 `2aab71c5f4e6067004542155d0464472e31e56575d5ea268f1d354cad6d08285`), and #6 rising chevrons into and out of ‘Five questions’ (rights clearance still required before any public use of sourced overlays).

10 December 2026, 16:35:59 HKT — Ken accepted the private v24 quiz excerpt (`v24/review/Kayla_quiz_v24.mp4`, SHA-256 `25fcced242e8f8a396ba721e29f50b16995ea85e0b1c0a69961e7528908b37b3`). Private review only; no full-programme render or publication.

## Private v25: colour-safe BT.709 encoding fix

Ken flagged a shift in Kayla’s hair colour between 8.66 s and 9.27 s in private v24. Root cause was `v23/tools/native.py` feeding full-range BT.601 Chromium JPEGs into FFmpeg without colour-matrix conversion while tagging output BT.709. Private v25 rebuilt frames from lossless sRGB PNGs with explicit full-range RGB → limited-range BT.709 conversion (`engine/native_colour_safe.py`).

10 December 2026, 16:56:06 HKT — Ken accepted private v25 (`v25/review/Kayla_quiz_v25.mp4`, SHA-256 `d2d9d249e0fff226dd67016550b74dccee15dd5cb8e56abd9c61205bf0efebb4`; 739 frames, 1920×1080/30, audio byte-identical to v24 at −16.25 LUFS / −1.92 dBTP). Private review only; nothing published.

## 13 December 2026 — fresh rebuild from scratch with HyperFrames

At 13:19–13:25 HKT on 13 December 2026, Ken decided to redo *The present and the past* from scratch in a new chat using HeyGen’s open-source **HyperFrames** framework (`https://hyperframes.heygen.com/`), rewriting the script himself to be more concise, unifying intro, body and outro into one cohesive visual system, and elevating kinetic typography and visualisations.

All 132 rights-cleared reusable Kayla assets (transparent logos, Design A character expressions, 6 full-body RGBA lip-sync sprites in `sprites/lip_sync_frames/`, fonts, music, SFX including `countdown_tick.wav` and `ding.wav`, MIT icons, Laomedeia voice sample/library takes, reference clips and `native_colour_safe.py`) were packed into `Kayla_reusable_assets_hyperframes_starter.zip` (85.76 MB; SHA-256 `e958a13b42646d7ccab89cc292cc446352f194908a4cf46380a314100eb5a30d`) for the new chat. Private review MP4s and uncleared third-party transition overlays were excluded. Historical v1–v25 records and the October public release remain preserved untouched.
