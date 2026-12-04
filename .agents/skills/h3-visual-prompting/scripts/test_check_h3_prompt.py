"""Deterministic regressions for the H3 text checker; no model generation."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check_h3_prompt import check_body, check_input_limits, parse_asset_counts

T2VA = "integrated_multimodal_description: [Shot 1] A cat sits.\noverall_soundscape: Quiet room.\nnon_diegetic_music: N/A"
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
        for raw in ('{}', '[]', '{', '{"Picture":true,"Video":0,"Audio":0}',
                    '{"Picture":-1,"Video":0,"Audio":0}', '{"Picture":1.5,"Video":0,"Audio":0}'):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                parse_asset_counts(raw)

    def test_opt_in_length(self):
        check_input_limits("猫abc", max_body_chars=4)
        with self.assertRaises(ValueError):
            check_input_limits("猫abc", max_body_chars=3)
        check_input_limits("x" * 7001)

    def run_cli(self, prompt, *args):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "prompt.txt"
            path.write_text(prompt, encoding="utf-8")
            return subprocess.run([sys.executable, str(Path(__file__).with_name("check_h3_prompt.py")),
                                   str(path), "--mode", "ref2va", "--duration", "10", *args],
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


if __name__ == "__main__":
    unittest.main()
