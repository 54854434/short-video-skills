"""Deterministic regressions for the H3 text checker; no model generation."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check_h3_prompt import check_body, check_input_limits, parse_asset_counts

T2VA = "integrated_multimodal_description: [Shot 1] A cat sits.\noverall_soundscape: Quiet room.\nnon_diegetic_music: N/A"
I2VA = (
    "For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.\n\n"
    "integrated_multimodal_description: [Shot 1] The cat shown in <Picture 1> blinks slowly.\n"
    "overall_soundscape: Quiet room.\n"
    "non_diegetic_music: N/A"
)
FL2VA = (
    "How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the "
    "0.00-second mark of the target video; Picture 2 (from Shot 1) aligns with the 8.00-second mark of the target video.\n\n"
    "integrated_multimodal_description: [Shot 1] Starting from Picture 1, the cyclist opens the umbrella "
    "with a crisp click and settles into Picture 2.\n"
    "overall_soundscape: Rain on pavement and a crisp metallic click.\n"
    "non_diegetic_music: N/A"
)
L2VA = (
    "How the reference pictures align with the target video — <Picture 1> (from [Shot 1]) aligns with the "
    "6.00-second mark of the target video.\n\n"
    "integrated_multimodal_description: [Shot 1] An intact glass slides and settles into the final layout of <Picture 1>.\n"
    "overall_soundscape: A light tap and glass crash.\n"
    "non_diegetic_music: N/A"
)
REF2VA = """subject_definitions:
<Subject 1> is the cat in <Picture 1>.
summary:
[reference generation] The cat sits.
retention_analysis:
<Subject 1>: fully_preserved - appearance.
detailed_description:
[Shot 1] <Subject 1> sits.
overall_soundscape:
Quiet room.
non_diegetic_music:
N/A"""
COUNTS = '{"Picture":1,"Video":0,"Audio":0}'


def wrap(body):
    return ("[SHOT_START]\n**时长**: 10 秒\n===H3_PROMPT===\n" + body
            + '\n===SCENE_INSTRUCTION===\n{"slots":["角色:猫"]}'
            + '\n===VIDEO_INSTRUCTION===\n{"slots":[]}'
            + '\n===AUDIO_INSTRUCTION===\n{"slots":[]}\n[SHOT_END]')


class CheckerTests(unittest.TestCase):
    def test_valid_modes(self):
        self.assertEqual(check_body(T2VA, "t2va", 10), 1)
        self.assertEqual(check_body(REF2VA, "ref2va", 10), 1)

    def test_t2va_rejects_full_reference_labels(self):
        for kind in ("Subject", "Picture", "Video", "Audio"):
            with self.subTest(kind=kind), self.assertRaisesRegex(ValueError, "T2VA uses a text-only body"):
                check_body(T2VA.replace("A cat", f"<{kind} 1>"), "t2va", 10)

    def test_strict_reference_coverage_accepts_source_only_picture(self):
        self.assertEqual(check_body(REF2VA, "ref2va", 10, strict_reference_coverage=True), 1)

    def test_strict_reference_coverage_rejects_undefined_body_label(self):
        prompt = REF2VA.replace("<Subject 1> sits.", "<Subject 2> sits.")
        with self.assertRaisesRegex(ValueError, "detailed_description references undefined <Subject 2>"):
            check_body(prompt, "ref2va", 10, strict_reference_coverage=True)

    def test_strict_reference_coverage_rejects_unused_declared_label(self):
        prompt = (
            REF2VA.replace("<Picture 1>.", "<Picture 1>.\n<Subject 2> is the toy in <Picture 2>.")
            .replace("appearance.", "appearance.\n<Subject 2>: fully_preserved - toy.")
        )
        with self.assertRaisesRegex(ValueError, "declares <Subject 2>, but it is never referenced"):
            check_body(prompt, "ref2va", 10, strict_reference_coverage=True)

    def test_strict_reference_coverage_requires_retention_row(self):
        prompt = REF2VA.replace("summary:\n", "<Subject 2> is the rug in <Picture 1>.\nsummary:\n")
        with self.assertRaisesRegex(ValueError, "missing a row for <Subject 2>"):
            check_body(prompt, "ref2va", 10, strict_reference_coverage=True)

    def test_strict_reference_coverage_rejects_duplicate_definition(self):
        prompt = REF2VA.replace("summary:\n", "<Subject 1> is another cat.\nsummary:\n")
        with self.assertRaisesRegex(ValueError, "defines <Subject 1> more than once"):
            check_body(prompt, "ref2va", 10, strict_reference_coverage=True)

    def test_strict_reference_coverage_rejects_duplicate_retention_row(self):
        prompt = REF2VA.replace("detailed_description:\n",
                                "<Subject 1>: fully_preserved - repeated.\ndetailed_description:\n")
        with self.assertRaisesRegex(ValueError, "retention_analysis repeats <Subject 1>"):
            check_body(prompt, "ref2va", 10, strict_reference_coverage=True)

    def test_strict_reference_coverage_rejects_undeclared_picture_in_summary(self):
        prompt = REF2VA.replace("[reference generation] The cat sits.",
                                "[reference generation] <Picture 1> defines the cat.")
        with self.assertRaisesRegex(ValueError, "summary references undefined <Picture 1>"):
            check_body(prompt, "ref2va", 10, strict_reference_coverage=True)

    def test_strict_reference_coverage_allows_declared_picture_anchor(self):
        prompt = REF2VA.replace("summary:\n",
                                "<Picture 1> is a storyboard anchor for [Shot 1].\nsummary:\n")
        prompt = prompt.replace("retention_analysis:\n",
                                "retention_analysis:\n<Picture 1> ([Shot 1] storyboard): fully_preserved - composition.\n")
        prompt = prompt.replace("[Shot 1] <Subject 1> sits.",
                                "[Shot 1] <Picture 1> anchors the composition; <Subject 1> sits.")
        self.assertEqual(check_body(prompt, "ref2va", 10, strict_reference_coverage=True), 1)

    def test_strict_reference_coverage_rejects_undefined_retention_row(self):
        prompt = REF2VA.replace("detailed_description:\n",
                                "<Picture 2>: fully_preserved - composition.\ndetailed_description:\n")
        with self.assertRaisesRegex(ValueError, "contains undefined <Picture 2>"):
            check_body(prompt, "ref2va", 10, strict_reference_coverage=True)

    def test_strict_reference_coverage_is_ref2va_only(self):
        with self.assertRaisesRegex(ValueError, "applies only to Ref2VA"):
            check_body(T2VA, "t2va", 10, strict_reference_coverage=True)

    def test_retention_visual_markers(self):
        for kind in ("Subject", "Picture", "Video"):
            for marker in ("fully_preserved", "partially_preserved", "attribute_transfer", "weak_reference"):
                with self.subTest(kind=kind, marker=marker):
                    prompt = REF2VA.replace("<Subject 1>: fully_preserved", f"<{kind} 1> (appears in [Shot 1]): {marker}")
                    self.assertEqual(check_body(prompt, "ref2va", 10), 1)

    def test_retention_audio_markers(self):
        for marker in ("fully_copy", "partially_copy", "reference", "weak_reference"):
            with self.subTest(marker=marker):
                prompt = REF2VA.replace("detailed_description:", f"<Audio 1>: {marker} - sound.\ndetailed_description:")
                self.assertEqual(check_body(prompt, "ref2va", 10), 1)

    def test_retention_rejects_wrong_kind_and_unknown_values(self):
        for kind, markers in (("Audio", ("fully_preserved", "partially_preserved", "attribute_transfer", "REFERENCE", "")),
                              ("Subject", ("fully_copy", "partially_copy", "reference", "fully_preservd")),
                              ("Picture", ("reference",)), ("Video", ("fully_copy",))):
            for marker in markers:
                with self.subTest(kind=kind, marker=marker):
                    prompt = REF2VA.replace("<Subject 1>: fully_preserved - appearance.", f"<{kind} 1> (role: [Shot 1]): {marker}")
                    with self.assertRaisesRegex(ValueError, f"retention_analysis: <{kind} 1> has invalid marker"):
                        check_body(prompt, "ref2va", 10)

    def test_retention_does_not_infer_roles_or_scan_other_fields(self):
        prompt = REF2VA.replace("<Subject 1>: fully_preserved - appearance.",
                                 "<Subject 1>: fully_preserved - appearance, not reference.\nLegacy prose without a structured entry.")
        prompt = prompt.replace("Quiet room.", "Quiet room. <Audio 1>: partially_preserved is discussed in prose.")
        self.assertEqual(check_body(prompt, "ref2va", 10), 1)
        self.assertEqual(check_body(T2VA + " fully_preserved", "t2va", 10), 1)

    def test_retention_cli_wrapped_rejects_wrong_audio_marker(self):
        prompt = REF2VA.replace("detailed_description:", "<Audio 1> (used in [Shot 1]): partially_preserved - voice.\ndetailed_description:")
        result = self.run_cli(wrap(prompt))
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("<Audio 1> has invalid marker 'partially_preserved'", result.stderr)

    def test_retention_comparison_uses_same_validation(self):
        from compare_h3_prompts import load_prompt
        self.assertEqual(load_prompt(REF2VA, "ref2va", 10)["shots"].keys(), {1})
        with self.assertRaisesRegex(ValueError, "invalid marker"):
            load_prompt(REF2VA.replace("fully_preserved", "fully_copy"), "ref2va", 10)

    def test_opening_timestamp_and_cut(self):
        with self.assertRaises(ValueError):
            check_body(T2VA.replace("[Shot 1]", "[Shot 1] At 00:00.000"), "t2va", 10)
        with self.assertRaises(ValueError):
            check_body(T2VA.replace("A cat sits.", "A cat sits. [Shot 2] At 00:10.000, cut."), "t2va", 10)

    def test_identity_picture_is_source_only(self):
        check_input_limits(REF2VA, parse_asset_counts(COUNTS))

    def test_out_of_range_or_disabled_inputs(self):
        for tag in ("<Picture 2>", "<Picture 0>", "<Video 1>", "<Audio 1>"):
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                check_input_limits(REF2VA + tag, parse_asset_counts(COUNTS))

    def test_independent_counts_and_unused_sources(self):
        check_input_limits("<Picture 2> <Video 1> <Audio 3>",
                           {"Picture": 4, "Video": 1, "Audio": 3})

    def test_invalid_counts(self):
        self.assertEqual(parse_asset_counts('{Picture:1,Video:0,Audio:0}'), {"Picture": 1, "Video": 0, "Audio": 0})
        self.assertEqual(parse_asset_counts('Picture=2,Video=1,Audio=1'), {"Picture": 2, "Video": 1, "Audio": 1})
        self.assertEqual(parse_asset_counts('1,0,0'), {"Picture": 1, "Video": 0, "Audio": 0})
        for raw in ('{}', '[]', '{', '{"Picture":true,"Video":0,"Audio":0}',
                    '{"Picture":-1,"Video":0,"Audio":0}', '{"Picture":1.5,"Video":0,"Audio":0}',
                    'Picture=-1,Video=0,Audio=0', '1,true,0', '1,0'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_asset_counts(raw)

    def test_opt_in_length(self):
        check_input_limits("猫abc", max_body_chars=4)
        with self.assertRaises(ValueError):
            check_input_limits("猫abc", max_body_chars=3)
        check_input_limits("x" * 7001)

    def run_cli(self, prompt, *args, mode="ref2va", duration="10"):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "prompt.txt"
            path.write_text(prompt, encoding="utf-8")
            return subprocess.run([sys.executable, str(Path(__file__).with_name("check_h3_prompt.py")),
                                   str(path), "--mode", mode, "--duration", str(duration), *args],
                                  capture_output=True, text=True, encoding="utf-8")

    def test_cli_strict_reference_coverage(self):
        result = self.run_cli(wrap(REF2VA), "--strict-reference-coverage")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_cli_wrapped_body_excludes_metadata(self):
        result = self.run_cli(wrap(REF2VA), "--asset-counts", COUNTS,
                              "--max-body-chars", str(len(REF2VA)))
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_cli_multi_segment_counts_need_separate_checks(self):
        prompt = wrap(REF2VA) + "\n" + wrap(REF2VA)
        self.assertEqual(self.run_cli(prompt).returncode, 0)
        self.assertNotEqual(self.run_cli(prompt, "--asset-counts", COUNTS).returncode, 0)

    def test_cli_failure_and_legacy_default(self):
        prompt = REF2VA.replace("<Picture 1>", "<Picture 2>")
        self.assertEqual(self.run_cli(prompt).returncode, 0)
        self.assertNotEqual(self.run_cli(prompt, "--asset-counts", COUNTS).returncode, 0)
        self.assertNotEqual(self.run_cli(REF2VA, "--max-body-chars", "0").returncode, 0)
        self.assertNotEqual(self.run_cli(REF2VA, "--max-body-chars", "1").returncode, 0)

    def test_keyframe_modes_accept_official_headers(self):
        i2va_two_shots = I2VA.replace("slowly.", "slowly. [Shot 2] At 00:05.000, the cat jumps down.")
        fl2va_two_shots = FL2VA.replace("Shot 1) aligns with the 8.00", "Shot 2) aligns with the 8.00").replace(
            "and settles into Picture 2", "[Shot 2] At 00:04.000, she settles into Picture 2"
        )
        l2va_two_shots = L2VA.replace("[Shot 1]) aligns with the 6.00", "[Shot 2]) aligns with the 6.00").replace(
            "and settles into", "[Shot 2] At 00:03.000, it settles into"
        )
        for mode, duration, prompt, counts in (
            ("i2va", 10, I2VA, '{"Picture":1,"Video":0,"Audio":0}'),
            ("i2va", 10, i2va_two_shots, '{"Picture":1,"Video":0,"Audio":0}'),
            ("fl2va", 8, FL2VA, '{"Picture":2,"Video":0,"Audio":0}'),
            ("fl2va", 8, fl2va_two_shots, '{"Picture":2,"Video":0,"Audio":0}'),
            ("l2va", 6, L2VA, '{"Picture":1,"Video":0,"Audio":0}'),
            ("l2va", 6, l2va_two_shots, '{"Picture":1,"Video":0,"Audio":0}'),
        ):
            with self.subTest(mode=mode, duration=duration):
                result = self.run_cli(prompt, "--asset-counts", counts, mode=mode, duration=duration)
                self.assertEqual(result.returncode, 0, result.stderr)

    def test_keyframe_modes_reject_header_mismatches_and_1160_wrapper(self):
        for mode, duration, prompt, pattern in (
            ("i2va", 10, I2VA.replace("\n\n", "\n"), "followed by one blank line"),
            ("i2va", 10, I2VA.replace("<Picture 1>", "Picture 1"), "I2VA alignment header"),
            ("fl2va", 8, FL2VA.replace("Picture 1 (from Shot 1)", "<Picture 1> (from [Shot 1])"), "FL2VA alignment header"),
            ("fl2va", 8, FL2VA.replace("8.00-second", "8-second"), "FL2VA alignment header"),
            ("fl2va", 10, FL2VA, "does not match --duration 10s"),
            ("fl2va", 8, FL2VA.replace("Picture 2 (from Shot 1)", "Picture 2 (from Shot 2)"), "Shot 2"),
            ("l2va", 6, L2VA.replace("<Picture 1> (from [Shot 1])", "Picture 1 (from Shot 1)"), "L2VA alignment header"),
            ("l2va", 6, L2VA.replace("6.00-second", "8.00-second"), "does not match --duration 6s"),
            ("i2va", 10, I2VA.replace("blinks slowly.", "sees <Picture 2>."), "allows Picture index 1..1"),
            ("fl2va", 8, FL2VA.replace("Picture 2.", "Picture 3."), "allows Picture index 1..2"),
            ("fl2va", 8, FL2VA.replace("Picture 2.", "<Subject 1>."), "supports keyframe Picture references only"),
            ("i2va", 10, wrap(I2VA), "must not use a \\[SHOT_START\\] 1160 wrapper"),
            ("fl2va", 8, wrap(FL2VA), "must not use a \\[SHOT_START\\] 1160 wrapper"),
            ("l2va", 6, wrap(L2VA), "must not use a \\[SHOT_START\\] 1160 wrapper"),
        ):
            with self.subTest(mode=mode, pattern=pattern):
                result = self.run_cli(prompt, mode=mode, duration=duration)
                self.assertEqual(result.returncode, 2)
                self.assertRegex(result.stderr, pattern)

        insufficient = self.run_cli(FL2VA, "--asset-counts", COUNTS, mode="fl2va", duration=8)
        self.assertEqual(insufficient.returncode, 2)
        self.assertIn("requires at least 2 Picture input(s)", insufficient.stderr)

    def test_dialogue_tag_placement_and_language_prefix(self):
        good_dialogue = T2VA.replace("A cat sits.", 'A woman (S1) says: <d>[Chinese] 到了。</d>')
        self.assertEqual(check_body(good_dialogue, "t2va", 10), 1)
        for bad in (
            T2VA.replace("A cat sits.", "A woman (S1) says: <d>到了。</d>"),
            T2VA.replace("Quiet room.", "<d>[Chinese] 到了。</d> Quiet room."),
            T2VA.replace("N/A", "<d>[English] Song.</d>"),
        ):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                check_body(bad, "t2va", 10)

    def test_1160_ref2va_slot_bindings_and_passthrough_compatibility(self):
        two_refs = (
            REF2VA.replace("<Picture 1>.", "<Picture 1>.\n<Subject 2> is the toy in <Picture 2>.\n<Video 1> is motion.\n<Audio 1> is voice.")
            .replace("appearance.", "appearance.\n<Subject 2>: fully_preserved - toy.\n<Video 1>: fully_preserved - motion.\n<Audio 1>: reference - voice.")
            .replace("[Shot 1] <Subject 1> sits.", "[Shot 1] <Subject 1> plays with <Subject 2> using <Video 1> and <Audio 1>.")
        )
        valid_wrapped = (
            "[SHOT_START]\n**时长**: 10 秒\n===H3_PROMPT===\n" + two_refs
            + '\n===SCENE_INSTRUCTION===\n{"slots":["角色:猫","道具:球"]}'
            + '\n===VIDEO_INSTRUCTION===\n{"slots":["视频:动作A"]}'
            + '\n===AUDIO_INSTRUCTION===\n{"slots":["音频:音色A"]}\n[SHOT_END]'
        )
        self.assertEqual(self.run_cli(valid_wrapped, "--strict-reference-coverage").returncode, 0)

        for broken, expected in (
            (valid_wrapped.replace('"道具:球"', '').replace(',]', ']'), "<Picture 2> exceeds SCENE_INSTRUCTION slot count (1)"),
            (valid_wrapped.replace('["视频:动作A"]', '[]'), "<Video 1> exceeds VIDEO_INSTRUCTION slot count (0)"),
            (valid_wrapped.replace('["音频:音色A"]', '[]'), "<Audio 1> exceeds AUDIO_INSTRUCTION slot count (0)"),
            (valid_wrapped.replace('"角色:猫"', '"视频:动作A"'), "SCENE_INSTRUCTION has incompatible slot type '视频'"),
            (valid_wrapped.replace('"视频:动作A"', '"角色:猫"'), "VIDEO_INSTRUCTION has incompatible slot type '角色'"),
            (valid_wrapped.replace('"音频:音色A"', '"场景:客厅"'), "AUDIO_INSTRUCTION has incompatible slot type '场景'"),
        ):
            with self.subTest(expected=expected):
                res = self.run_cli(broken, "--strict-reference-coverage")
                self.assertEqual(res.returncode, 2)
                self.assertIn(expected, res.stderr)

        empty_scene_passthrough = wrap(REF2VA).replace('["角色:猫"]', '[]')
        self.assertEqual(self.run_cli(empty_scene_passthrough).returncode, 0)
        strict_empty_scene = self.run_cli(empty_scene_passthrough, "--strict-reference-coverage")
        self.assertEqual(strict_empty_scene.returncode, 2)
        self.assertIn("<Picture 1> exceeds SCENE_INSTRUCTION slot count (0)", strict_empty_scene.stderr)

    def test_multiparagraph_single_shot_t2va_with_layered_soundscape(self):
        layered = (
            "[SHOT_START]\n"
            "**时长**: 10 秒\n"
            "===H3_PROMPT===\n"
            "integrated_multimodal_description: [Shot 1] Live-action medium shot under cool streetlight and warm doorway spill. "
            "The camera pushes in with small amplitude at slow speed.\n\n"
            "She delivers two dry, hollow knocks on the wood and waits with closed lips.\n"
            "overall_soundscape: Steady night rain patters on clay tiles while low air ambience continues underneath. "
            "Two crisp dry knocks precede stillness.\n"
            "non_diegetic_music: Sparse low-register piano notes at a slow tempo, fading cleanly.\n"
            "===SCENE_INSTRUCTION===\n{\"slots\":[]}\n"
            "===VIDEO_INSTRUCTION===\n{\"slots\":[]}\n"
            "===AUDIO_INSTRUCTION===\n{\"slots\":[]}\n"
            "[SHOT_END]"
        )
        res = self.run_cli(layered, "--mode", "t2va", "--duration", "10", "--asset-counts", COUNTS)
        self.assertEqual(res.returncode, 0, res.stderr)

    def test_ref2va_summary_prefix_and_speaker_hygiene(self):
        good_multi = REF2VA.replace("[reference generation]", "[reference generation + audio reference]")
        self.assertEqual(check_body(good_multi, "ref2va", 10), 1)
        for bad in (
            REF2VA.replace("[reference generation] ", ""),
            REF2VA.replace("[reference generation]", "[r2v]"),
            REF2VA.replace("[reference generation]", "[reference generation + reference generation]"),
            REF2VA.replace("appearance.", "appearance for <Subject 1> (S1)."),
            T2VA.replace("A cat sits.", "A cat (S0) says <d>[English] Meow.</d>"),
        ):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                check_body(bad, "t2va" if "(S0)" in bad else "ref2va", 10)

    def test_1160_declared_duration_enforced_without_cli_duration(self):
        late_cut = wrap(T2VA.replace("A cat sits.", "A cat sits. [Shot 2] At 00:10.500, it stretches.")).replace(
            '["角色:猫"]', "[]"
        )
        res = self.run_cli(late_cut, "--mode", "t2va")
        self.assertEqual(res.returncode, 2)
        self.assertIn("Cut times must increase and stay within the video duration", res.stderr)

    def test_gold_standard_example_files(self):
        examples_dir = Path(__file__).resolve().parent.parent / "references" / "examples"
        cmd = [sys.executable, str(Path(__file__).resolve().parent / "check_h3_prompt.py")]
        cases = (
            ("door-key-t2va.txt", ["--mode", "t2va", "--duration", "10", "--asset-counts", '{"Picture":0,"Video":0,"Audio":0}']),
            ("biscuit-1160.txt", ["--mode", "t2va", "--asset-counts", '{"Picture":0,"Video":0,"Audio":0}']),
            ("ref2va-dialogue-1160.txt", ["--mode", "ref2va", "--strict-reference-coverage",
                                          "--asset-counts", '{"Picture":2,"Video":0,"Audio":1}']),
            ("fl2va-umbrella-native.txt", ["--mode", "fl2va", "--duration", "8",
                                           "--asset-counts", '{"Picture":2,"Video":0,"Audio":0}']),
        )
        for filename, extra_args in cases:
            with self.subTest(filename=filename):
                res = subprocess.run([*cmd, str(examples_dir / filename), *extra_args],
                                     capture_output=True, text=True, check=False)
                self.assertEqual(res.returncode, 0, res.stderr)


    def test_v10_audio_slot_prefixes_and_syntax_hygiene(self):
        with_audio_def = (
            REF2VA.replace("<Picture 1>.", "<Picture 1>.\n<Audio 1> is the voice-timbre reference for <Subject 1> (S1).")
            .replace("appearance.", "appearance.\n<Audio 1>: reference - voice.")
            .replace("[Shot 1] <Subject 1> sits.", "[Shot 1] <Subject 1> (S1) speaks using <Audio 1>: <d>[English] Hi.</d>")
        )
        for prefix in ("音频:音色A", "音色:音色A", "配乐:主配乐", "念白:旁白"):
            with self.subTest(prefix=prefix):
                wrapped_ok = (
                    "[SHOT_START]\n**时长**: 10 秒\n===H3_PROMPT===\n" + with_audio_def
                    + '\n===SCENE_INSTRUCTION===\n{"slots":["角色:角色A"]}'
                    + '\n===VIDEO_INSTRUCTION===\n{"slots":[]}'
                    + f'\n===AUDIO_INSTRUCTION===\n{{"slots":["{prefix}"]}}\n[SHOT_END]'
                )
                self.assertEqual(self.run_cli(wrapped_ok, "--strict-reference-coverage").returncode, 0)

        bare_cut = T2VA.replace("A cat sits.", "A cat sits. At 00:05.000, it stretches.")
        with self.assertRaisesRegex(ValueError, r"must begin with \[Shot N\]"):
            check_body(bare_cut, "t2va", 10)
        weighted = T2VA.replace("A cat sits.", "A (fluffy:1.5) cat sits.")
        with self.assertRaisesRegex(ValueError, "weight syntax"):
            check_body(weighted, "t2va", 10)
        fenced = "```text\n" + T2VA + "\n```"
        with self.assertRaisesRegex(ValueError, "markdown code blocks"):
            check_body(fenced, "t2va", 10)
        uncompiled = wrap(REF2VA.replace("<Picture 1>", "@角色A"))
        res = self.run_cli(uncompiled)
        self.assertEqual(res.returncode, 2)
        self.assertIn("uncompiled @slot", res.stderr)

if __name__ == "__main__":
    unittest.main()
