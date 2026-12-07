"""Compare two single-segment H3 prompts across all five modes. No rendering or semantic scoring."""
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
    check_1160_slot_bindings, check_body, parse_1160_segments,
    parse_fields, split_mode_header,
)


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


DIALOGUE = re.compile(r"<d>(.*?)</d>", re.S)
SOURCE = re.compile(r"<(?:Picture|Video|Audio) \d+>")
SUBJECT = re.compile(r"<Subject \d+>")
SPEAKER = re.compile(r"\((S[1-9]\d*(?:\s*,\s*S[1-9]\d*)*)\)")


def binding_regions(fields, desc, prefix, shots):
    regions = {}
    for field, value in fields.items():
        if field == desc:
            regions[(field, None)] = prefix
            regions.update(((field, n), shot) for n, shot in shots.items())
        else:
            regions[(field, None)] = value
    return regions


def extract_bindings(regions):
    """Textual co-occurrence only; do not infer identity from prose."""
    dialogue, references, subjects = [], [], {}
    for (field, shot), value in regions.items():
        cursor = 0
        for match in DIALOGUE.finditer(value):
            context = re.split(r"[.!?;。！？；\n]", value[cursor:match.start()])[-1]
            groups = SPEAKER.findall(context)
            marker = (sorted(set(re.findall(r"S\d+", groups[0])), key=lambda s: int(s[1:]))
                      if len(groups) == 1 else None)
            dialogue.append(dict(field=field, shot=shot, payload=match.group(1), marker=marker))
            cursor = match.end()
        outside = DIALOGUE.sub(lambda m: " " + "\n" * m[0].count("\n"), value)
        tags = Counter(SOURCE.findall(outside))
        if tags:
            references.append(dict(field=field, shot=shot, tags=dict(sorted(tags.items()))))
        if field == "subject_definitions":
            for line in outside.splitlines():
                subject = SUBJECT.match(line.lstrip())
                if subject and set(SUBJECT.findall(line)) == {subject[0]}:
                    sources = SOURCE.findall(line)
                    if sources:
                        subjects.setdefault(subject[0], Counter()).update(sources)
    return dict(dialogue=dialogue, reference_locations=references,
                subject_sources={s: dict(sorted(tags.items())) for s, tags in sorted(subjects.items())})


def binding_changes(before, after):
    a, b = before["bindings"], after["bindings"]
    ad, bd = a["dialogue"], b["dialogue"]
    am, bm = a["subject_sources"], b["subject_sources"]
    flags = {
        "dialogue_locations_changed": [(d["field"], d["shot"]) for d in ad] !=
                                      [(d["field"], d["shot"]) for d in bd],
        "speaker_markers_changed": any(x["marker"] is not None and y["marker"] is not None
                                       and x["marker"] != y["marker"]
                                       for x, y in zip(ad, bd)) if before["dialogue"] == after["dialogue"] else False,
        "reference_locations_changed": a["reference_locations"] != b["reference_locations"],
        "subject_reference_bindings_changed": any(am[s] != bm[s] for s in am.keys() & bm.keys()),
    }
    review = []
    for field, shot in dict.fromkeys([*before["regions"], *after["regions"]]):
        old = before["regions"].get((field, shot), "")
        new = after["regions"].get((field, shot), "")
        if old == new:
            continue
        reasons = []
        if DIALOGUE.search(old) or DIALOGUE.search(new):
            reasons.append("dialogue_context_changed")
            if any(d["marker"] is None and (d["field"], d["shot"]) == (field, shot) for d in ad + bd):
                reasons.append("dialogue_marker_unresolved")
        if SOURCE.search(old) or SOURCE.search(new):
            reasons.append("reference_context_changed")
        if field == "subject_definitions":
            reasons.append("subject_definition_changed")
            if am.keys() != bm.keys():
                reasons.append("subject_reference_coverage_changed")
        if reasons:
            review.append(dict(field=field, shot=shot, reasons=reasons))
    return flags, review


def load_prompt(text, mode, duration):
    text = text.strip()
    slots = None
    metadata = None
    section_slots = None
    effective_duration = duration
    if text.startswith("[SHOT_START]"):
        segments = parse_1160_segments(text, mode, duration)
        if len(segments) != 1:
            raise ValueError("Compare one independent segment at a time.")
        parts = SECTION_PATTERN.split(SEGMENT_PATTERN.fullmatch(text).group(1))
        metadata = parts[0].strip()
        slots = {name: json.loads(raw) for name, raw in zip(SECTIONS_1160[1:], parts[4::2])}
        body, section_slots, effective_duration = segments[0]
    else:
        body = text
    check_body(body, mode, effective_duration)
    if section_slots is not None:
        check_1160_slot_bindings(body, section_slots, mode)
    header, fields_text, _ = split_mode_header(body, mode, effective_duration)
    fields = parse_fields(fields_text, mode)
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
    prefix = desc[:matches[0].start()].strip()
    regions = binding_regions(fields, DESCRIPTION_FIELDS[mode], prefix, shots)
    return {
        "regions": regions, "bindings": extract_bindings(regions),
        "header": header, "body": body, "fields": fields, "shots": shots, "cuts": cuts,
        "prefix": prefix, "slots": slots,
        "metadata": metadata, "dialogue": re.findall(r"<d>(.*?)</d>", body, re.S),
        "references": Counter(re.findall(r"<(?:Picture|Video|Audio) \d+>", body)),
        "body_sha256": sha256(body), "normalized_input_sha256": sha256(text),
    }


def compare(before, after, mode, allow_shots=None, allow_fields=(),
            allow_cuts=False, allow_dialogue=False, allow_slots=False,
            allow_references=False, allow_metadata=False, allow_header=False):
    desc = DESCRIPTION_FIELDS[mode]
    changed_fields = [f for f in MODE_FIELDS[mode] if before["fields"][f] != after["fields"][f]]
    changed_shots = sorted(n for n in before["shots"].keys() | after["shots"].keys()
                           if before["shots"].get(n) != after["shots"].get(n))
    flags = {
        "header_changed": before["header"] != after["header"],
        "cut_sequence_changed": before["cuts"] != after["cuts"],
        "dialogue_payload_changed": before["dialogue"] != after["dialogue"],
        "reference_occurrences_changed": before["references"] != after["references"],
        "slots_changed": before["slots"] != after["slots"],
        "metadata_changed": before["metadata"] != after["metadata"],
        "description_prefix_changed": before["prefix"] != after["prefix"],
    }
    extra_flags, manual_review = binding_changes(before, after)
    flags.update(extra_flags)
    violations = []
    # Scope restrictions are opt-in; the structural locks apply by default.
    if allow_shots is not None:
        violations += [f"Shot {n} changed outside scope" for n in changed_shots if n not in allow_shots]
        violations += [f"Field {f} changed outside scope" for f in changed_fields
                       if f != desc and f not in allow_fields]
        if flags["description_prefix_changed"] and desc not in allow_fields:
            violations.append("Description prefix changed outside scope")
    for key, allowed in (("header_changed", allow_header),
                         ("cut_sequence_changed", allow_cuts),
                         ("dialogue_payload_changed", allow_dialogue),
                         ("dialogue_locations_changed", allow_dialogue),
                         ("speaker_markers_changed", allow_dialogue),
                         ("reference_occurrences_changed", allow_references),
                         ("reference_locations_changed", allow_references),
                         ("subject_reference_bindings_changed", allow_references),
                         ("slots_changed", allow_slots),
                         ("metadata_changed", allow_metadata)):
        if flags[key] and not allowed:
            violations.append(key)
    return {
        "status": "scope_violation" if violations else "text_checks_passed",
        "mode": mode, "changed_fields": changed_fields, "changed_shots": changed_shots,
        "flags": flags, "violations": violations,
        "manual_review_required": bool(manual_review), "manual_review": manual_review,
        "before": {k: before[k] for k in ("body_sha256", "normalized_input_sha256", "cuts", "bindings")},
        "after": {k: after[k] for k in ("body_sha256", "normalized_input_sha256", "cuts", "bindings")},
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
    for name in ("cuts", "dialogue", "slots", "references", "metadata", "header"):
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
                         args.allow_references, args.allow_metadata, args.allow_header)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=True, indent=2))
    return 1 if report["violations"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
