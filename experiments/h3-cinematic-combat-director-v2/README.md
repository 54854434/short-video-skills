# H3 Cinematic Combat Director V2 — Experimental

**Status:** isolated experiment; not merged into `main`  
**Branch:** `experiment/h3-cinematic-combat-director-v2`  
**Base:** `f030b40dac0a3b746aebdd0fe4f6f5d2e29ea58f`

## Files in this branch

- `H3_Cinematic_Combat_Director_Skill_V2.md` — director architecture, combat choreography, continuity, camera, VFX, audio and QA guidance.
- `common_prompt_v2.txt` — global visual/character design brief. It is not a standalone H3 model body and must only be used through a verified common-prompt input path, or merged into the segment's `detailed_description`.
- `examples/segment-01-ref2va-compiled-draft.txt` — one Segment 1 example compiled into the official six-field Ref2VA body shape.
- `V2_AUDIT.md` — source comparison, content corrections, checks and verification limits.

The seven-segment, fourteen-shot director sheet is included in the accompanying downloadable experiment ZIP, not copied into the production skill tree. It remains a project-specific working draft; the exact Picture slot mapping and local 1160 common-prompt injection have not been verified.

## Safe-use rule

Keep production `main` as the stable baseline. This branch does not replace or modify any existing production Skill, route, reference source, or user file. Do not paste the director sheet directly into H3. Compile each segment into the official six-field Ref2VA body, confirm real asset slots and 1160 wiring, then run the repository H3 checker before generation.

## Validation boundary

Seven segments and fourteen director shots received static continuity, camera, and 24fps frame-alignment review. The Segment 1 Ref2VA example now passes the repository's exact `check_h3_prompt.py` for six-field order, retention marker syntax, two shots and the 10-second duration. The H3 checker and prompt-comparison regression suites ran 36 offline tests successfully. A synthetic 1160 wrapper with placeholder slot metadata also passed the wrapper parser; it is not a real 1160 graph or asset-binding test. No actual Picture slot counts, common-prompt injection path, local 1160 node graph or runtime logs were available. No H3 generation, ComfyUI execution, audio generation, DAW mix or rendered-video comparison was performed. This is a content/format refinement, not proof of improved generated-video quality.
