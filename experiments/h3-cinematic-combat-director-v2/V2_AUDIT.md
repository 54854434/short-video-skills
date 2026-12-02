# V2 Audit — H3 Cinematic Combat Director

## Scope and safety

- Production baseline: `main` at `f030b40dac0a3b746aebdd0fe4f6f5d2e29ea58f`.
- Work branch: `experiment/h3-cinematic-combat-director-v2`.
- This package is isolated under `experiments/`; it does not overwrite any existing Skill, source file or production route.
- The four source files were user-provided conversation attachments: `CombatChoreographyLibrary.md`, `Field-TestedLessons.md`, `common_prompt.txt`, and `主提示词.txt`. They are not copied into this branch.

## Content-level corrections made

1. **Enemy-state continuity:** the initial three-beast group in Segment 2 is tracked explicitly: the lead beast collapses after losing its foreleg, the second remains down after ribcage damage, and the third is bisected and kicked through the column. Four fresh reinforcements enter at the end of Segment 2. Segments 3–5 track those same four; Segment 6 destroys those four. This clarifies the existing Segment 2 handoff that already introduced four fresh beasts.
2. **Weapon hand continuity:** Segment 2 visibly moves the right hand from rune-channeling back to the same hilt before the first cleave. Segment 3 keeps the greatsword in the left hand while the right hand throws the plasma lance, then visibly regrips the same hilt before the 360-degree cleave. Segment 4 explicitly releases the right hand from the two-hand grip while the left maintains control, then uses the right hand for lightning. Segment 5 opens the right fist and regrips the same hilt before the vertical charge.
3. **Readable 360-degree action:** Segment 3 specifies a planted pivot, one readable rotation and a stable forward-facing recovery; the four reinforcements are battered but remain alive for the next segment.
4. **One camera per shot:** hidden focal-length/platform changes were removed from the Segment 1 eye close-up/launch, Segment 2 split-body/kick, Segment 4 ground action, and Segment 6 impact/crater reveal. Each `[Shot]` block now describes one continuous platform and one fixed focal length; actual cuts occur at the shot boundary.
5. **24fps integer-frame timing:** cut points and internal timecodes are rounded from integer frame counts. Segment 2–7 retain the source-described 22-frame context + 240-frame performance + 12-frame tail (274 decoded frames, 11.4167s) as a project assumption from the original 24fps timebase. A seven-frame impact frame is 0.2917s; a ten-frame step-frame accent is 0.4167s.
6. **Official H3 field compliance:** the extra top-level `visibility_gate` and `reference_usage` fields were removed. Visibility is embedded in `detailed_description`; reference responsibility is embedded in `subject_definitions` and `retention_analysis`. The director sheet uses the six Ref2VA field names in order. The project-specific `& 10 &` separators and time-range shot headers remain director/1160 notes, not official H3 model syntax.
7. **Compiled example:** Segment 1 has a separate Ref2VA six-field example at `examples/segment-01-ref2va-compiled-draft.txt`, using `[Shot 1]` and `[Shot 2] At 00:04.500` syntax.

## Static checks performed

- Seven segments found.
- Each segment has exactly six top-level Ref2VA field names in the expected order: `subject_definitions`, `summary`, `retention_analysis`, `detailed_description`, `overall_soundscape`, `non_diegetic_music`.
- Each segment contains two director shot blocks; their durations fall within the 4.5–5.5s target, subject to millisecond display rounding.
- All displayed segment cut points and internal timecodes were checked against integer 24fps frame positions (nearest-millisecond representation).
- Each shot block was checked for multiple focal lengths and hidden internal camera cuts; the intended transitions are at shot boundaries.
- Segment 1 compiled example passed a local structural check for six-field order, `[reference generation]`, retention row, consecutive shot numbers and official cut-marker shape.

## Not verified

- The exact repository `check_h3_prompt.py` was not executed in this pass; the compiled example was checked against its documented field/shot rules with a local structural check.
- No actual Picture assets, slot counts, 1160 JSON, ComfyUI node graph or runtime logs were available for this package; asset binding and common-prompt injection are unverified.
- The 22-frame/12-frame context policy and output duration were not re-tested on the live local workflow.
- No H3 video generation, multi-segment continuity run, Foley generation, DAW mix, blind review or A/B test was performed.
- Therefore this is a content/format refinement, not evidence of improved generated-video quality.

## Next validation step

1. Confirm the actual 1160 workflow's global-prompt injection and segment frame handling.
2. Bind the real Warrior/Observer design references and verify Picture numbering for each segment.
3. Run the compiled Segment 1 Ref2VA example through `check_h3_prompt.py` and the actual workflow.
4. Generate only Segment 1 first; inspect character identity, camera path, hand state, fog response and dialogue silence before compiling/testing all seven segments.
5. Promote only after rendered evidence supports the changes; keep `main` untouched until then.