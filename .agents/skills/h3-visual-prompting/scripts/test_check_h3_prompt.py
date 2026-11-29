"""Regression checks for the H3 validator. Run with python scripts/test_check_h3_prompt.py."""

from copy import deepcopy
from pathlib import Path
import sys
import unittest

# The bundled Windows Python does not add the script directory to sys.path.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_h3_prompt import check_prompt


EXAMPLES = Path(__file__).resolve().parents[1] / "references" / "examples"
REF2VA = (EXAMPLES / "courtyard-ring-1160.txt").read_text(encoding="utf-8")
T2VA = (EXAMPLES / "biscuit-1160.txt").read_text(encoding="utf-8")


def bindings(*slots):
    rows = [
        {"slot": slot, "name": f"Asset {index}", "file": f"asset{index}.png"}
        for index, slot in enumerate(slots, start=1)
    ]
    return [{"planned": rows, "loaded": deepcopy(rows)}]


class CheckPromptTests(unittest.TestCase):
    def test_existing_examples(self):
        self.assertEqual(check_prompt(REF2VA, "ref2va", 10), (1, 2))
        self.assertEqual(check_prompt(T2VA, "t2va", 10), (1, 1))

    def test_bad_or_wrong_section_slot_rejected(self):
        for bad in ("不存在的槽位", "视频:视频A", "场景:角色A"):
            with self.subTest(slot=bad), self.assertRaises(ValueError):
                check_prompt(REF2VA.replace("场景:场景A", bad), "ref2va")

    def test_number_beyond_declared_slots_rejected(self):
        for bad in ("<Picture 0>", "<Picture 9>", "<Video 1>", "<Audio 1>"):
            with self.subTest(tag=bad), self.assertRaisesRegex(ValueError, "reference number|exceeds"):
                check_prompt(REF2VA.replace("<Picture 1>", bad), "ref2va")

    def test_duplicate_slot_rejected_even_with_different_notation(self):
        prompt = REF2VA.replace('"场景:场景A"', '"场景:场景A","场景A"')
        with self.assertRaisesRegex(ValueError, "repeats slot"):
            check_prompt(prompt, "ref2va")

    def test_picture_and_audio_slot_variants(self):
        prompt = REF2VA.replace("场景:场景A", "分镜:分镜A").replace(
            '===AUDIO_INSTRUCTION===\n{"slots":[]}',
            '===AUDIO_INSTRUCTION===\n{"slots":["音频:音色A"]}',
        ).replace("Quiet courtyard ambience", "Quiet courtyard ambience from <Audio 1>")
        self.assertEqual(check_prompt(prompt, "ref2va"), (1, 2))

    def test_duration_falls_back_to_each_segment(self):
        prompt = REF2VA.replace("00:06.000", "00:12.000")
        with self.assertRaisesRegex(ValueError, "stay within"):
            check_prompt(prompt, "ref2va")
        shorter = REF2VA.replace("10 秒", "8 秒").replace("**时长**:", "**时长**：")
        self.assertEqual(check_prompt(REF2VA + "\n" + shorter, "ref2va"), (2, 4))
        with self.assertRaisesRegex(ValueError, "panel duration"):
            check_prompt(shorter, "ref2va", 10)

    def test_unbound_reference_rejected_unless_actual_binding_provided(self):
        blank = REF2VA.replace('["场景:场景A"]', "[]")
        with self.assertRaisesRegex(ValueError, "exceeds the 0 Picture"):
            check_prompt(blank, "ref2va")
        self.assertEqual(check_prompt(blank, "ref2va", bindings=bindings("场景A")), (1, 2))

    def test_native_body_with_manually_loaded_references(self):
        body = REF2VA.split("===H3_PROMPT===", 1)[1].split("===SCENE_INSTRUCTION===", 1)[0]
        self.assertEqual(check_prompt(body, "ref2va"), (1, 2))
        with self.assertRaisesRegex(ValueError, "exceeds"):
            check_prompt(body.replace("<Picture 1>", "<Picture 2>"), "ref2va", bindings=bindings("场景A"))

    def test_loaded_name_file_and_order(self):
        prompt = REF2VA.replace('"场景:场景A"', '"场景:场景A","角色:角色A"')
        listing = bindings("场景A", "角色A")
        self.assertEqual(check_prompt(prompt, "ref2va", bindings=listing), (1, 2))
        for bad_key in ("file", "name"):
            with self.subTest(key=bad_key), self.assertRaisesRegex(ValueError, "Loaded Picture"):
                bad = deepcopy(listing)
                bad[0]["loaded"][0][bad_key] = "Different"
                check_prompt(prompt, "ref2va", bindings=bad)
        listing[0]["loaded"].reverse()
        with self.assertRaisesRegex(ValueError, "out of order"):
            check_prompt(prompt, "ref2va", bindings=listing)

    def test_planned_order_matches_wrapped_slot_order(self):
        prompt = REF2VA.replace('"场景:场景A"', '"场景:场景A","角色:角色A"')
        with self.assertRaisesRegex(ValueError, "Planned Picture"):
            check_prompt(prompt, "ref2va", bindings=bindings("角色A", "场景A"))

    def test_standalone_director_heading_rejected(self):
        bad = REF2VA.replace(
            "\noverall_soundscape:",
            "\nENVIRONMENTAL STATE CONTINUITY - CRITICAL\nCheck the prop.\n\noverall_soundscape:",
        )
        with self.assertRaisesRegex(ValueError, "director heading"):
            check_prompt(bad, "ref2va")


if __name__ == "__main__":
    unittest.main()
