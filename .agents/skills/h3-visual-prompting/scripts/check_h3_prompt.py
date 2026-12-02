"""Check a MiniMax H3 model body or a complete 1160 prompt for T2VA or Ref2VA."""

import argparse
import json
import math
from pathlib import Path
import re


AUDIO_FIELDS = ("overall_soundscape", "non_diegetic_music")
DESCRIPTION_FIELDS = {
    "t2va": "integrated_multimodal_description",
    "ref2va": "detailed_description",
}
MODE_FIELDS = {
    "t2va": (DESCRIPTION_FIELDS["t2va"], *AUDIO_FIELDS),
    "ref2va": (
        "subject_definitions", "summary", "retention_analysis",
        DESCRIPTION_FIELDS["ref2va"], *AUDIO_FIELDS,
    ),
}
FIELD_PATTERN = re.compile(
    r"(?m)^(" + "|".join(dict.fromkeys(sum(MODE_FIELDS.values(), ()))) + r"):[ \t]*"
)
SHOT_PATTERN = re.compile(r"\[Shot (\d+)\]")
CUT_PATTERN = re.compile(r"At (\d{2}):([0-5]\d)\.(\d{3})\b")
OPENING_TIMECODE_PATTERN = re.compile(r"(?:(?:At|From)\s+)?\d{1,2}:[0-5]\d(?:\.\d+)?\b", re.IGNORECASE)
SEGMENT_PATTERN = re.compile(r"(?ms)^\[SHOT_START\][ \t]*\n(.*?)^\[SHOT_END\][ \t]*$")
SECTION_PATTERN = re.compile(r"(?m)^===([A-Z0-9_]+)===[ \t]*$")
SECTIONS_1160 = ("H3_PROMPT", "SCENE_INSTRUCTION", "VIDEO_INSTRUCTION", "AUDIO_INSTRUCTION")
SEGMENT_DURATION_PATTERN = re.compile(r"(?m)^\*\*时长\*\*:[ \t]*(\d+(?:\.\d+)?)[ \t]*秒[ \t]*$")


# MiniMax Ref2VA retention markers are fixed English values by reference kind.
VISUAL_RETENTION = ("fully_preserved", "partially_preserved", "attribute_transfer", "weak_reference")
AUDIO_RETENTION = ("fully_copy", "partially_copy", "reference", "weak_reference")
RETENTION_ROW = re.compile(
    r"^\s*<(?P<kind>Subject|Picture|Video|Audio) (?P<index>\d+)>"
    r"\s*(?:\([^\n]*?\))?\s*:\s*(?P<marker>\S*)"
)

DEFINITION_ROW = re.compile(r"^\s*<(Subject|Picture|Video|Audio) (\d+)>")
REFERENCE_TAG = re.compile(r"<(Subject|Picture|Video|Audio) (\d+)>")


def check_retention_markers(analysis):
    """Check explicit rows only, not reference coverage or semantic fidelity."""
    for line in analysis.splitlines():
        match = RETENTION_ROW.match(line)
        if not match:
            continue
        kind, index, marker = match.group("kind", "index", "marker")
        allowed = AUDIO_RETENTION if kind == "Audio" else VISUAL_RETENTION
        if marker not in allowed:
            raise ValueError(
                f"retention_analysis: <{kind} {index}> has invalid marker {marker!r}; "
                f"expected one of {', '.join(allowed)}."
            )



def check_reference_coverage(fields):
    """Check Ref2VA label declarations and cross-field references, not their meaning."""
    declared = []
    definition_lines = fields["subject_definitions"].splitlines()
    for line in definition_lines:
        match = DEFINITION_ROW.match(line)
        if match:
            declared.append((match.group(1), int(match.group(2))))

    if not declared:
        raise ValueError("subject_definitions must define tracked reference labels on separate lines.")

    declared_set = set(declared)
    duplicates = sorted(
        (label for label in declared_set if declared.count(label) > 1),
        key=lambda label: (label[0], label[1]),
    )
    if duplicates:
        label = duplicates[0]
        raise ValueError(f"subject_definitions defines {format_reference_label(label)} more than once.")

    # Picture/Video tags may appear only as source provenance inside a Subject
    # definition. Subject and Audio tags must themselves have definitions.
    for line in definition_lines:
        row = DEFINITION_ROW.match(line)
        row_label = (row.group(1), int(row.group(2))) if row else None
        for match in REFERENCE_TAG.finditer(line):
            label = (match.group(1), int(match.group(2)))
            if label == row_label:
                continue
            if label[0] in ("Subject", "Audio") and label not in declared_set:
                raise ValueError(
                    f"subject_definitions references undefined {format_reference_label(label)}."
                )

    retained = []
    for line in fields["retention_analysis"].splitlines():
        match = RETENTION_ROW.match(line)
        if match:
            retained.append((match.group("kind"), int(match.group("index"))))
    retained_set = set(retained)
    duplicate_rows = sorted(
        (label for label in retained_set if retained.count(label) > 1),
        key=lambda label: (label[0], label[1]),
    )
    if duplicate_rows:
        label = duplicate_rows[0]
        raise ValueError(f"retention_analysis repeats {format_reference_label(label)}.")
    missing_rows = sorted(declared_set - retained_set, key=lambda label: (label[0], label[1]))
    if missing_rows:
        label = missing_rows[0]
        raise ValueError(f"retention_analysis is missing a row for {format_reference_label(label)}.")
    extra_rows = sorted(retained_set - declared_set, key=lambda label: (label[0], label[1]))
    if extra_rows:
        label = extra_rows[0]
        raise ValueError(f"retention_analysis contains undefined {format_reference_label(label)}.")

    for field, value in fields.items():
        if field in ("subject_definitions", "retention_analysis"):
            continue
        for match in REFERENCE_TAG.finditer(value):
            label = (match.group(1), int(match.group(2)))
            if label not in declared_set:
                raise ValueError(
                    f"{field} references undefined {format_reference_label(label)}."
                )


def format_reference_label(label):
    return f"<{label[0]} {label[1]}>"


def parse_fields(prompt, mode):
    headers = list(FIELD_PATTERN.finditer(prompt))
    if not headers or headers[0].start() != 0:
        raise ValueError("Start with the first model field. Pass the model body as plain text.")
    if tuple(header.group(1) for header in headers) != MODE_FIELDS[mode]:
        raise ValueError(f"Expected fields in this order: {', '.join(MODE_FIELDS[mode])}.")

    fields = {}
    for index, header in enumerate(headers):
        end = headers[index + 1].start() if index + 1 < len(headers) else len(prompt)
        contents = prompt[header.end():end]
        if not contents.strip():
            raise ValueError(f"Empty field: {header.group(1)}.")
        if mode == "t2va" and contents.startswith("\n"):
            raise ValueError(f"Start the value of {header.group(1)} on the field's own line.")
        fields[header.group(1)] = contents.strip()
    return fields


def check_shots(description, mode, duration):
    shots = list(SHOT_PATTERN.finditer(description))
    numbers = [int(shot.group(1)) for shot in shots]
    if not shots or numbers != list(range(1, len(shots) + 1)):
        raise ValueError("Use consecutive shot numbers starting at [Shot 1].")
    if mode == "t2va" and shots[0].start() != 0:
        raise ValueError("Place [Shot 1] immediately after integrated_multimodal_description:.")
    if OPENING_TIMECODE_PATTERN.match(description[shots[0].end():].lstrip()):
        raise ValueError("Start [Shot 1] with the scene description. Keep timing ranges in the director's notes.")

    previous_time = 0.0
    for shot in shots[1:]:
        cut = CUT_PATTERN.match(description[shot.end():].lstrip())
        if not cut:
            raise ValueError(f"{shot.group(0)} must start with At MM:SS.mmm.")
        minutes, seconds, milliseconds = map(int, cut.groups())
        time = minutes * 60 + seconds + milliseconds / 1000
        if time <= previous_time or (duration is not None and time >= duration):
            raise ValueError("Cut times must increase and stay within the video duration.")
        previous_time = time
    return len(shots)


def check_1160_slots(section, raw_slots, mode):
    try:
        instruction = json.loads(raw_slots)
    except json.JSONDecodeError as error:
        raise ValueError(f"{section} must contain valid JSON: {error.msg}.") from error
    slots = instruction.get("slots") if isinstance(instruction, dict) else None
    if not isinstance(slots, list) or any(not isinstance(slot, str) for slot in slots):
        raise ValueError(f"{section} needs a slots array containing strings.")
    if mode == "t2va" and slots:
        raise ValueError(f"{section} must have empty slots for a text-only segment.")


def parse_1160_bodies(prompt, mode, duration):
    bodies = []
    previous_end = 0
    for index, block in enumerate(SEGMENT_PATTERN.finditer(prompt), start=1):
        content = block.group(1)
        if prompt[previous_end:block.start()].strip() or "[SHOT_START]" in content:
            raise ValueError(f"Unmatched segment markers around segment {index}.")
        parts = SECTION_PATTERN.split(content)
        if tuple(parts[1::2]) != SECTIONS_1160:
            raise ValueError(f"Segment {index} needs sections in order: {', '.join(SECTIONS_1160)}.")
        metadata, body, scene, video, audio = parts[::2]
        declared = SEGMENT_DURATION_PATTERN.search(metadata)
        if declared and duration is not None and float(declared.group(1)) != duration:
            raise ValueError(f"Segment {index} lists {declared.group(1)}s, panel duration is {duration:g}s.")
        for section, raw_slots in zip(SECTIONS_1160[1:], (scene, video, audio)):
            check_1160_slots(section, raw_slots, mode)
        bodies.append(body.strip())
        previous_end = block.end()
    if not bodies or prompt[previous_end:].strip():
        raise ValueError("Match each [SHOT_START] with [SHOT_END].")
    return bodies


def check_body(prompt, mode, duration, strict_reference_coverage=False):
    fields = parse_fields(prompt, mode)
    if strict_reference_coverage and mode != "ref2va":
        raise ValueError("--strict-reference-coverage applies only to Ref2VA.")
    if mode == "ref2va":
        check_retention_markers(fields["retention_analysis"])
        if strict_reference_coverage:
            check_reference_coverage(fields)
    if mode == "t2va" and re.search(r"<(?:Picture|Video|Audio) \d+>", prompt):
        raise ValueError("T2VA uses a text-only body. Choose a reference mode for asset tags.")
    return check_shots(fields[DESCRIPTION_FIELDS[mode]], mode, duration)


def parse_asset_counts(raw):
    """Counts of actually enabled source inputs, in their own categories."""
    try:
        counts = json.loads(raw)
    except json.JSONDecodeError as error:
        raise ValueError("--asset-counts must be a JSON object.") from error
    if (not isinstance(counts, dict) or set(counts) != {"Picture", "Video", "Audio"}
            or any(type(value) is not int or value < 0 for value in counts.values())):
        raise ValueError("--asset-counts requires nonnegative integer Picture, Video and Audio counts.")
    return counts


def check_input_limits(body, asset_counts=None, max_body_chars=None):
    if max_body_chars is not None and len(body) > max_body_chars:
        raise ValueError(f"Model body has {len(body)} characters; selected limit is {max_body_chars}.")
    if asset_counts is not None:
        for kind, raw_index in re.findall(r"<(Picture|Video|Audio) (\d+)>", body):
            index = int(raw_index)
            if not 1 <= index <= asset_counts[kind]:
                raise ValueError(f"<{kind} {index}> is outside the enabled {kind} count ({asset_counts[kind]}).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt", type=Path)
    parser.add_argument("--mode", choices=MODE_FIELDS, required=True)
    parser.add_argument("--duration", type=float)
    parser.add_argument("--asset-counts", help='Actual inputs for one segment, e.g. {"Picture":1,"Video":0,"Audio":0}')
    parser.add_argument("--max-body-chars", type=int, help="Explicit runtime-specific model-body character limit")
    parser.add_argument("--strict-reference-coverage", action="store_true",
                        help="For Ref2VA, require defined labels, matching retention rows, and declared cross-field references")
    args = parser.parse_args()
    if args.max_body_chars is not None and args.max_body_chars <= 0:
        parser.error("--max-body-chars must be positive.")
    if args.duration is not None and (not math.isfinite(args.duration) or args.duration <= 0):
        parser.error("--duration must be a positive number of seconds.")
    try:
        prompt = args.prompt.read_text(encoding="utf-8-sig").strip()
        wrapped = prompt.startswith("[SHOT_START]")
        bodies = parse_1160_bodies(prompt, args.mode, args.duration) if wrapped else [prompt]
        asset_counts = parse_asset_counts(args.asset_counts) if args.asset_counts is not None else None
        if asset_counts is not None and len(bodies) != 1:
            raise ValueError("--asset-counts applies to one segment; check segments separately.")
        shot_count = 0
        for body in bodies:
            shot_count += check_body(body, args.mode, args.duration,
                                      strict_reference_coverage=args.strict_reference_coverage)
            check_input_limits(body, asset_counts, args.max_body_chars)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(
        f"H3 {args.mode}: {len(bodies)} segment(s), {len(MODE_FIELDS[args.mode])} fields per segment, "
        f"{shot_count} shot(s)."
    )


if __name__ == "__main__":
    main()
