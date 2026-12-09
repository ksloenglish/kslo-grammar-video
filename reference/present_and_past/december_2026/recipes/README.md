# December 2026 authored motion recipes

This text-only kit preserves B · Editorial Type v3, the separately approved horizontal section sweep, and the numbered comparison/colour-transform logic for styles **9, 8, 6, 5, 4**. Source snapshots retain the authored bytes, layouts, timing and algorithms. They are not a lesson, playable preview or media archive.

## Files and restoration map

The original source root is `/home/ubuntu/kslo_grammar/style_choices_20261209`. Each `.txt` is an inert source snapshot: restore it to the original relative filename listed in [manifest.json](manifest.json), removing only the final `.txt`. Do not execute snapshots in this public kit. The manifest records every source filename, byte count and SHA-256; [SHA256SUMS](SHA256SUMS) covers the delivered files except itself. [verify_kit.py](verify_kit.py) performs read-only text, syntax and numerical checks; [TEST_REPORT.md](TEST_REPORT.md) records the results.

| Recipe | Authored snapshots |
|---|---|
| Editorial v3 | [B.html.txt](editorial_v3/B.html.txt), [stage.html.txt](editorial_v3/stage.html.txt), [render.py.txt](editorial_v3/render.py.txt) |
| Horizontal sweep | [stage.html.txt](transition_01/stage.html.txt), [render.py.txt](transition_01/render.py.txt), [audio/build_mix.py.txt](transition_01/audio/build_mix.py.txt) |
| Original Editorial sound recipe | [audio.py.txt](audio.py.txt) |
| Numbered comparison | [stage.html.txt](numbered_WCcL67LS88Q/stage.html.txt), [build.py.txt](numbered_WCcL67LS88Q/build.py.txt), [finish.py.txt](numbered_WCcL67LS88Q/finish.py.txt) |
| Style 8 palette revision | [recolour.py.txt](numbered_WCcL67LS88Q/palette_v2/recolour.py.txt), [verify.py.txt](numbered_WCcL67LS88Q/palette_v2/verify.py.txt) |

`transition_01/B.html` is byte-identical to `editorial_v3/B.html`. Restore the one B snapshot to **both** locations; the duplicate is intentionally omitted from this compact kit. Preserve the directory hierarchy: the scripts derive paths from `__file__`, and the palette revision imports its parent's `build.py`.

## Recorded approvals and provenance

Approval facts are distilled from the authored `NOTES.md` at the source root, with timing and provenance cross-checked against the respective authored storyboards. No transcript, analysis log, third-party webpage or private notes file is copied into this kit.

On 9 December 2026 HKT, B was selected at 15:14; its right-column spacing revision was accepted at 15:20. The agreement note stays beneath ‘She plays’, with the recorded **101 px visible-ink-to-divider clearance** at full HD. Kayla may narrate off screen when a comparison needs the width. The horizontal sample was approved separately at 15:32; it does not replace the established reusable Kayla transition clip.

The numbered comparison is a separate reference: Spidy Intro, YouTube ID **WCcL67LS88Q**, [demonstration](https://www.youtube.com/watch?v=WCcL67LS88Q), [creator's template page](https://spidyintro.blogspot.com/2021/07/top-10-smooth-transitions-effects-green.html). Styles 9, 6, 5 and 4 were accepted at 17:14. Style 8 alone was recoloured to the Editorial palette; the revised five-style preview was accepted at 17:18. These are preview/design approvals, not a revised body script, full lesson or permission to publish or redistribute supplied overlays. Earlier rejected adaptations are not included or revived.

| Order | Style / creator file ID | Original source frame switches |
|---|---|---|
| 0 | 9 · Corner sweep · `1zrHa2GVFvHyQY50ENWWMvZYEWQJULM57` | background B from `t >= 25`; decode through `t = 54` |
| 1 | 8 · Diamond rings · `1zqzjy1y-SW-PJTI1ArUbn3boLI_9DFxL` | A for `t < 28`; centre hand-off at `t = 28`; B for `t > 28`; decode through `t = 52` |
| 2 | 6 · Rising chevron · `1zk7D8wzhscF9yq-QbJjPAR6jiXaU4DtN` | B from `t >= 14`; decode through `t = 33` |
| 3 | 5 · Square grid · `1zbXsgRhTIaMqB_4inIO2WshrYtYWNWIZ` | B from `t >= 17`; decode through `t = 40`; creator's filename ‘New Project 5’ |
| 4 | 4 · Dot grid · `1zS3j1RCFG7_jXogtun_ZAIwhisA9dQmr` | B from `t >= 19`; decode through `t = 49` |

IDs are transcribed from `numbered_WCcL67LS88Q/source/ids.json` and its authored storyboard. The manifest includes the five `https://drive.google.com/file/d/<ID>/view` provenance links. These external URLs are identifiers, not bundled assets or newly verified download/permission guarantees.

## Asset resolution and rights boundary

No font, logo, image, audio, MP4, third-party HTML/JSON, cache, credential, private transcript or generated reel is included. The `assets/`, `source/`, `internal/` and `output/` dependencies referenced by the snapshots are deliberately absent here. The manifest identifies original local paths and hashes; all listed originals were present at inspection unless explicitly marked otherwise.

The public series asset repository is `https://github.com/ksloenglish/kslo-grammar-video`, branch `main`, as documented by the series skill. Recoverable **font/logo candidates** are `fonts/Nunito.ttf`, `fonts/Fredoka.ttf` and `brand/logo_white.png` there. Matching local copies were checked at `/home/ubuntu/kslo_grammar/recovery/skill_sync_dec09/setup_check/anonymous-assets/`; their hashes equal the three study asset copies. Remote URLs were not retested by this task. Public availability does not establish blanket redistribution rights; retain the repository's existing rights and notices. Nothing is downloaded or copied from that repository by this kit.

For each restored study folder (`editorial_v3`, `transition_01`, `numbered_WCcL67LS88Q`), resolve the fonts to `assets/Nunito.ttf`, `assets/Fredoka.ttf`, and the authentic transparent logo to `assets/logo_white.png`. The manifest gives expected hashes and public candidate URLs. Use the original bytes when exact typography or branding matters. The system serif stack uses **Liberation Serif**, with **DejaVu Serif** as B's fallback; the inspected installed regular font paths/hashes are recorded. A different fallback may change ink positions, so it is not byte-identical visual recovery.

The Editorial stage defaults to `A` and still contains the authored A/B/C menu. Only B is included: its restored stage must use `?s=B`. Do not silently change that default or invent missing A/C pages. The body supplies `window.draw(seconds)`; the stage supplies `window.seek(seconds)`. Font/image readiness is handled by the original render recipe. Its default ABC render list is also preserved, not a command to run it here.

**Private dependencies remain private.** `audio.py` requires `fullrender_01/active/voice/prepared/R1.wav`, `04.wav`, and its baseline study music. The authored 11-second mix is `internal/sound.wav` / `sound.m4a`; these are omitted. The horizontal audio recipe points to `/home/ubuntu/kslo_grammar/fullrender_01/active/source/baseline_audio/music/study_bed.wav` and `sfx/whoosh.wav`. The numbered finish recipe needs `numbered_WCcL67LS88Q/internal/bed.wav`; its construction source is not present in the authored numbered folder. Restore that exact private mix from the owner's archive, rather than substituting music or claiming a faithful soundtrack.

The numbered build requires the five exact local `numbered_WCcL67LS88Q/source/{9,8,6,5,4}.mp4` files. They are third-party supplied green-screen overlays, not locally authored geometry. The manifest fingerprints those local source files. A file acquired later through a creator ID must match the recorded hash to count as the same local source; creator provenance alone does not prove byte identity. Obtain and restore them only with the necessary rights. **There is no generated approximation or redistributable fallback.** Without them, the recipes retain the compositor but cannot reconstruct the numbered effects.

The palette recipe also requires the original numbered `output/Kayla_numbered_styles_9_8_6_5_4.mp4`, the five original `internal/s{n}.mp4` segments and `internal/p8_0.png`, `p8_1.png` plates. It copies the plates to `palette_v2/internal/`, rebuilds only style 8, and stream-copies the other four segments plus the original encoded audio, chapters and metadata. Its verifier intentionally retains the original absolute comparison path `/home/ubuntu/upload/Kayla_numbered_styles_9_8_6_5_4.mp4`; that inspected attachment matches the v1 hash. Restore the exact v1 there for that verifier. Do not patch this archival snapshot to hide missing originals.

## Original layout, frame and palette rules

Editorial B's virtual body is **1920 × 974**, below the stage's **106 px** header. Colours are paper `#f4efe4`, ink `#262522`, vermilion `#9c2e1b`, with the authored 0.12 ink wash. The short rule is at body y=609; its text begins at x=996, y=647. Examples enter whole: left at 2.10 s, right at 3.28 s, each over 0.48 s. Subject underlines use 0.60 s. The lower rule starts at 4.80 s over 0.58 s; the two rule-line wipes start at 4.80/5.62 s over 0.64/0.74 s. Actual suffix focus begins at 7.60 s over 0.38 s; rule-ending focus begins at 8.02 s over 0.72 s. Animation is complete at 8.74 s and the full-bright layout holds through 11 s. Preserve cubic easing `1-(1-p)^3`, smoothstep `p*p*(3-2*p)` and the clamped seek. The render recipe samples `i/30`, zero-based frames **0–329**, not an inclusive frame at 11 s.

The horizontal stage holds the completed B body at `draw(10)`. Its dark page enters right-to-left from **1.30–2.10 s**; cream returns from **3.45–4.30 s**. The title enters at 1.62–2.18 s and migrates during 3.34–4.39 s with x=0→4, y=0→−180 and scale=1→0.555, plus its initial 92 px horizontal entry offset. The example appears at 4.22–4.64 s over a 16 px rise. Preserve the authored clipping, edge sine and easing; the fixed header does not sweep. Render sampling is zero-based **0–194**, 30 fps, 6.5 s. Sound uses the original music interval 12–18.5 s and one whoosh delayed 1.30 s; there is no return whoosh or narration. The audio snapshot preserves the gain, filters, fades and two-pass loudness logic.

Numbered output has five **120-frame** segments at 30 fps, totalling **600 frames**. Order is `[9,8,6,5,4]`. For segment index `i`, local output frame `f` is 0–119 and source frame `t=f-18`; the first 18 frames hold the outgoing plate. Plate A is `p{n}_{i%2}.png`, B is `p{n}_{1-i%2}.png`, so direction alternates. The effect region is **1696 × 954**, at global x=112, y=96, within the full-HD card. The header lies outside that compositing rectangle. Source frames are read sequentially from zero, scaled with Lanczos, without time stretching. After the inclusive last source frame, use the destination plate.

For style 8 at `t=28` only, the background starts as A and its centre becomes B: `hh=H//4`, `ww=W//4`, region `[hh:-hh, ww:-ww]`. It is not a full-card switch at the nominal peak. Preserve this inside/outside hand-off. For style 4 only, local `f>=108` fades the **entire image** with `max(0,1-(f-108)/8)` and rounding; frame 116 is black. The original proof picks are 9:`[5,15,25,34]`, 8:`[16,21,28,39]`, 6:`[5,9,13,21]`, 5:`[6,10,17,25]`, 4:`[6,11,20,35]`; proof frame lists are `[10] + [18+x for x in picks] + [95]`.

The compositor quantises RGB with `>>2` into a 64³ lookup. It fits each bin centre (`0,4,…,252` plus 1.5) to the nearest foreground/key mixture against green `[28,215,27]`. Original palettes are 9:`[66,37,252] / [253,253,253]`; 8:`[18,18,18] / [204,0,0] / [253,253,253]`; 6:`[26,26,26] / [253,253,253]`; 5:`[17,17,17]`; 4:`[16,16,16]`. Preserve the alpha correction `clip((aw-.023)/.954,0,1)`, rounding and premultiplied composite `(ink + bg*(255-alpha) + 127)//255`. These are the authored anti-aliased keying rules, not generic chroma-key settings.

The v2 transform classifies **original keyed foreground**, not card pixels. For style 8 only, it preserves every alpha value and maps black `[18,18,18]`→`[38,37,34]` (`#262522`), red `[204,0,0]`→`[156,46,27]` (`#9c2e1b`), and white `[253,253,253]`→`[244,239,228]` (`#f4efe4`). The annotation is original **zero-based global frame 159**, style-8 local frame 39 and source frame 21. The recorded annotation time is 5.306833 s (rounded 5.31 s); do not convert it into a new cut point or alter source timing. The historical verifier checks global frames `<120` or `>=240` for the other 480 decoded frames, plus unchanged encoded AAC. Those historical media checks were not rerun by this text-only task.

## Reconstruction versus archive identity

B and the horizontal sweep are visually reconstructable from these authored sources after restoring matching fonts/logo and the required runtime. Exact sound additionally needs the private originals. The numbered transitions need the five authorised source overlays; preserved algorithms alone are not their geometry.

The twelve source snapshots are byte-identical to the authored text files. **No byte-identical media archive is supplied.** Exact original MP4 identity is recovered only by restoring the original files whose filenames, sizes and SHA-256 values are in the manifest. Re-rendering can change encoded bytes, font metrics, JPEG intermediates, metadata or AAC even when it looks the same. Original browser/encoder/package versions were not pinned by these sources. Current inspection versions are recorded separately and are not a claim about the historical build environment; `pyloudnorm`, required by the original Editorial sound recipe, is absent from this inspected environment.

All delivered content stays in this recipes directory. No lesson/reel was built or rendered, no original was modified, and no commit, push or skill edit was performed.
