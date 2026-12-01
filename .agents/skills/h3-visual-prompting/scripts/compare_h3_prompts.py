"""Compare two single-segment T2VA/Ref2VA prompts. No rendering or semantic scoring."""
import argparse
from collections import Counter
import difflib
import hashlib
import json
import math
from pathlib import Path
import re

from check_h3_prompt import (
    DESCRIPTION_FIELDS, MODE_FIELDS, SHOT_PATTERN, CUT_PATTERN,
    SEGMENT_PATTERN, SECTION_PATTERN, SECTIONS_1160,
    check_body, parse_fields, parse_1160_bodies,
)


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_prompt(text, mode, duration):
    text = text.strip()
    slots = None
    metadata = None
    if text.startswith("[SHOT_START]"):
        bodies = parse_1160_bodies(text, mode, duration)
        if len(bodies) != 1:
            raise ValueError("Compare one independent segment at a time.")
        parts = SECTION_PATTERN.split(SEGMENT_PATTERN.fullmatch(text).group(1))
        metadata = parts[0].strip()
        slots = {name: json.loads(raw) for name, raw in zip(SECTIONS_1160[1:], parts[4::2])}
        body = bodies[0]
    else:
        body = text
    check_body(body, mode, duration)
    fields = parse_fields(body, mode)
    desc = fields[DESCRIPTION_FIELDS[mode]]
    matches = list(SHOT_PATTERN.finditer(desc))
    shots = {}
    cuts = []
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(desc)
        shots[int(match.group(1))] = desc[match.start():end].strip()
        cut = CUT_PATTERN.match(desc[match.end():].lstrip()) if i else None
        if cut:
            cuts.append(cut.group(0))
    return {
        "body": body, "fields": fields, "shots": shots, "cuts": cuts,
        "prefix": desc[:matches[0].start()].strip(), "slots": slots,
        "metadata": metadata, "dialogue": re.findall(r"<d>(.*?)</d>", body, re.S),
        "references": Counter(re.findall(r"<(?:Picture|Video|Audio) \d+>", body)),
        "body_sha256": sha256(body), "normalized_input_sha256": sha256(text),
    }


def compare(before, after, mode, allow_shots=None, allow_fields=(),
            allow_cuts=False, allow_dialogue=False, allow_slots=False,
            allow_references=False, allow_metadata=False):
    desc = DESCRIPTION_FIELDS[mode]
    changed_fields = [f for f in MODE_FIELDS[mode] if before["fields"][f] != after["fields"][f]]
    changed_shots = sorted(n for n in before["shots"].keys() | after["shots"].keys()
                           if before["shots"].get(n) != after["shots"].get(n))
    flags = {
        "cut_sequence_changed": before["cuts"] != after["cuts"],
        "dialogue_payload_changed": before["dialogue"] != after["dialogue"],
        "reference_occurrences_changed": before["references"] != after["references"],
        "slots_changed": before["slots"] != after["slots"],
        "metadata_changed": before["metadata"] != after["metadata"],
        "description_prefix_changed": before["prefix"] != after["prefix"],
    }
    violations = []
    # Scope restrictions are opt-in; the structural locks apply by default.
    if allow_shots is not None:
        violations += [f"Shot {n} changed outside scope" for n in changed_shots if n not in allow_shots]
        violations += [f"Field {f} changed outside scope" for f in changed_fields
                       if f != desc and f not in allow_fields]
        if flags["description_prefix_changed"] and desc not in allow_fields:
            violations.append("Description prefix changed outside scope")
    for key, allowed in (("cut_sequence_changed", allow_cuts),
                         ("dialogue_payload_changed", allow_dialogue),
                         ("reference_occurrences_changed", allow_references),
                         ("slots_changed", allow_slots),
                         ("metadata_changed", allow_metadata)):
        if flags[key] and not allowed:
            violations.append(key)
    return {
        "status": "scope_violation" if violations else "text_checks_passed",
        "mode": mode, "changed_fields": changed_fields, "changed_shots": changed_shots,
        "flags": flags, "violations": violations,
        "before": {k: before[k] for k in ("body_sha256", "normalized_input_sha256", "cuts")},
        "after": {k: after[k] for k in ("body_sha256", "normalized_input_sha256", "cuts")},
        "semantic_and_media_validation": "not_performed",
        "body_diff": "\n".join(difflib.unified_diff(before["body"].splitlines(),
                                                     after["body"].splitlines(),
                                                     fromfile="before", tofile="after", lineterm="")),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--mode", required=True, choices=MODE_FIELDS)
    parser.add_argument("--duration", required=True, type=float)
    parser.add_argument("--allow-shots", nargs="*", type=int, default=None,
                        help="Enable scope checking; empty list permits no shot edits")
    parser.add_argument("--allow-fields", nargs="*", default=[])
    for name in ("cuts", "dialogue", "slots", "references", "metadata"):
        parser.add_argument("--allow-" + name, action="store_true")
    args = parser.parse_args()
    if not math.isfinite(args.duration) or args.duration <= 0:
        parser.error("Duration must be positive and finite.")
    if any(n <= 0 for n in args.allow_shots or []):
        parser.error("Shot numbers must be positive.")
    if set(args.allow_fields) - set(MODE_FIELDS[args.mode]):
        parser.error("Unknown field for selected mode.")
    try:
        before, after = [load_prompt(p.read_text(encoding="utf-8-sig"), args.mode, args.duration)
                         for p in (args.before, args.after)]
        report = compare(before, after, args.mode, args.allow_shots, args.allow_fields,
                         args.allow_cuts, args.allow_dialogue, args.allow_slots,
                         args.allow_references, args.allow_metadata)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 1 if report["violations"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
