"""Check a MiniMax H3 model body or a complete 1160 prompt across all five modes."""

import argparse
import json
import math
from pathlib import Path
import re


AUDIO_FIELDS = ("overall_soundscape", "non_diegetic_music")
BASE_FIELDS = ("integrated_multimodal_description", *AUDIO_FIELDS)
KEYFRAME_MODES = ("i2va", "fl2va", "l2va")
DESCRIPTION_FIELDS = {
    "t2va": "integrated_multimodal_description",
    "i2va": "integrated_multimodal_description",
    "fl2va": "integrated_multimodal_description",
    "l2va": "integrated_multimodal_description",
    "ref2va": "detailed_description",
}
MODE_FIELDS = {
    "t2va": BASE_FIELDS,
    "i2va": BASE_FIELDS,
    "fl2va": BASE_FIELDS,
    "l2va": BASE_FIELDS,
    "ref2va": (
        "subject_definitions", "summary", "retention_analysis",
        "detailed_description", *AUDIO_FIELDS,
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
SLOT_PREFIXES_1160 = {
    "SCENE_INSTRUCTION": {"角色", "场景", "道具", "分镜", "其他", "character", "scene", "prop"},
    "VIDEO_INSTRUCTION": {"视频", "video"},
    "AUDIO_INSTRUCTION": {"音频", "音效", "音乐", "音色", "配乐", "念白", "audio"},
}

I2VA_HEADER = re.compile(
    r"^For the target video, at 0\.00 seconds into the target video, "
    r"<Picture 1> \(from \[Shot 1\]\) is fully referenced\.$"
)
FL2VA_HEADER = re.compile(
    r"^How the reference pictures align with the target video — "
    r"Picture 1 \(from Shot 1\) aligns with the 0\.00-second mark of the target video; "
    r"Picture 2 \(from Shot (?P<shot>\d+)\) aligns with the (?P<duration>\d+\.\d{2})-second mark of the target video\.$"
)
L2VA_HEADER = re.compile(
    r"^How the reference pictures align with the target video — "
    r"<Picture 1> \(from \[Shot (?P<shot>\d+)\]\) aligns with the (?P<duration>\d+\.\d{2})-second mark of the target video\.$"
)

DIALOGUE_TAG = re.compile(r"<d>(.*?)</d>", re.S)
DIALOGUE_LANG = re.compile(r"^\s*\[[^\[\]\s]+\]\s+\S", re.S)
SPEAKER_TAG = re.compile(r"\(S\d+(?:\s*,\s*S\d+)*\)")
ZERO_SPEAKER_TAG = re.compile(r"\((?:S\d+\s*,\s*)*S0(?:\s*,\s*S\d+)*\)")
SUMMARY_TASK_TYPES = (
    "keyframe completion",
    "reference generation",
    "video editing",
    "video continuation",
    "audio reuse",
    "audio reference",
)
SUMMARY_PREFIX = re.compile(r"^\[([^\[\]\n]+)\](?:\s+\S|$)")


# MiniMax Ref2VA retention markers are fixed English values by reference kind.
VISUAL_RETENTION = ("fully_preserved", "partially_preserved", "attribute_transfer", "weak_reference")
AUDIO_RETENTION = ("fully_copy", "partially_copy", "reference", "weak_reference")
RETENTION_ROW = re.compile(
    r"^\s*<(?P<kind>Subject|Picture|Video|Audio) (?P<index>\d+)>"
    r"\s*(?:\([^\n]*?\))?\s*:\s*(?P<marker>\S*)"
)

DEFINITION_ROW = re.compile(r"^\s*<(Subject|Picture|Video|Audio) (\d+)>")
REFERENCE_TAG = re.compile(r"<(Subject|Picture|Video|Audio) (\d+)>")
UNCOMPILED_AT_SLOT = re.compile(
    r"(?<![A-Za-z0-9_.])@(?:角色|场景|道具|分镜|其他|视频|音色|配乐|念白|音频|音效|音乐)[^\s，。、；：,.;:!?\"'<>]*"
)
WEIGHT_SYNTAX = re.compile(r"\([^\n():<>\[\]]+?:\s*(?:\d+(?:\.\d+)?)\)")
CODE_FENCE = re.compile(r"(?m)^\s*```")


def check_retention_markers(analysis):
    """Check explicit rows only, not reference coverage or semantic fidelity."""
    if SPEAKER_TAG.search(analysis):
        raise ValueError("retention_analysis must not contain speaker IDs such as (S1).")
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


def check_ref2va_summary(summary):
    """Check MiniMax Ref2VA square-bracketed task-type prefix."""
    match = SUMMARY_PREFIX.match(summary.strip())
    if not match:
        raise ValueError(
            "Ref2VA summary must begin with a square-bracketed task prefix such as [reference generation]."
        )
    parts = [part.strip() for part in match.group(1).split("+")]
    if not parts or any(not part for part in parts):
        raise ValueError("Ref2VA summary contains an empty task-type token inside [].")
    invalid = [part for part in parts if part not in SUMMARY_TASK_TYPES]
    if invalid:
        raise ValueError(
            f"Ref2VA summary has invalid task type {invalid[0]!r}; "
            f"expected from {', '.join(SUMMARY_TASK_TYPES)}."
        )
    if len(parts) != len(set(parts)):
        raise ValueError("Ref2VA summary must not repeat task-type markers inside [].")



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

    used_labels = set()
    for field, value in fields.items():
        if field in ("subject_definitions", "retention_analysis"):
            continue
        for match in REFERENCE_TAG.finditer(value):
            label = (match.group(1), int(match.group(2)))
            if label not in declared_set:
                raise ValueError(
                    f"{field} references undefined {format_reference_label(label)}."
                )
            used_labels.add(label)

    unused_labels = sorted(declared_set - used_labels, key=lambda label: (label[0], label[1]))
    if unused_labels:
        label = unused_labels[0]
        raise ValueError(
            f"subject_definitions declares {format_reference_label(label)}, "
            "but it is never referenced in summary, detailed_description, or audio fields."
        )


def format_reference_label(label):
    return f"<{label[0]} {label[1]}>"


def split_mode_header(prompt, mode, duration=None):
    """Extract and validate the alignment header for keyframe modes."""
    prompt = prompt.replace("\r\n", "\n")
    if mode not in KEYFRAME_MODES:
        return "", prompt, None

    lines = prompt.split("\n", 2)
    if len(lines) < 3 or lines[1] != "":
        raise ValueError(
            f"{mode.upper()} must start with the official alignment sentence followed by one blank line."
        )
    header, body = lines[0], lines[2]
    expected_shot = None
    if mode == "i2va":
        if not I2VA_HEADER.fullmatch(header):
            raise ValueError(
                "I2VA alignment header must match: For the target video, at 0.00 seconds into "
                "the target video, <Picture 1> (from [Shot 1]) is fully referenced."
            )
    elif mode == "fl2va":
        match = FL2VA_HEADER.fullmatch(header)
        if not match:
            raise ValueError(
                "FL2VA alignment header must match: How the reference pictures align with the "
                "target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the "
                "target video; Picture 2 (from Shot N) aligns with the S.SS-second mark of the "
                "target video."
            )
        expected_shot = int(match.group("shot"))
        header_duration = float(match.group("duration"))
        if expected_shot < 1 or header_duration <= 0:
            raise ValueError("FL2VA header shot index and duration must be positive.")
        if duration is not None and abs(header_duration - duration) > 1e-6:
            raise ValueError(
                f"FL2VA header duration {match.group('duration')}s does not match --duration {duration:g}s."
            )
    elif mode == "l2va":
        match = L2VA_HEADER.fullmatch(header)
        if not match:
            raise ValueError(
                "L2VA alignment header must match: How the reference pictures align with the "
                "target video — <Picture 1> (from [Shot N]) aligns with the S.SS-second mark of "
                "the target video."
            )
        expected_shot = int(match.group("shot"))
        header_duration = float(match.group("duration"))
        if expected_shot < 1 or header_duration <= 0:
            raise ValueError("L2VA header shot index and duration must be positive.")
        if duration is not None and abs(header_duration - duration) > 1e-6:
            raise ValueError(
                f"L2VA header duration {match.group('duration')}s does not match --duration {duration:g}s."
            )
    return header, body, expected_shot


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
        if mode != "ref2va" and contents.startswith("\n"):
            raise ValueError(f"Start the value of {header.group(1)} on the field's own line.")
        fields[header.group(1)] = contents.strip()
    return fields


def check_shots(description, mode, duration):
    shots = list(SHOT_PATTERN.finditer(description))
    numbers = [int(shot.group(1)) for shot in shots]
    if not shots or numbers != list(range(1, len(shots) + 1)):
        raise ValueError("Use consecutive shot numbers starting at [Shot 1].")
    if mode != "ref2va" and shots[0].start() != 0:
        raise ValueError("Place [Shot 1] immediately after integrated_multimodal_description:.")
    if OPENING_TIMECODE_PATTERN.match(description[shots[0].end():].lstrip()):
        raise ValueError("Start [Shot 1] with the scene description. Keep timing ranges in the director's notes.")

    previous_time = 0.0
    cut_positions = set()
    for shot in shots[1:]:
        tail = description[shot.end():]
        leading_ws = len(tail) - len(tail.lstrip())
        cut = CUT_PATTERN.match(tail.lstrip())
        if not cut:
            raise ValueError(f"{shot.group(0)} must start with At MM:SS.mmm.")
        cut_positions.add(shot.end() + leading_ws)
        minutes, seconds, milliseconds = map(int, cut.groups())
        time = minutes * 60 + seconds + milliseconds / 1000
        if time <= previous_time or (duration is not None and time >= duration):
            raise ValueError("Cut times must increase and stay within the video duration.")
        previous_time = time
    no_dialogue = DIALOGUE_TAG.sub(lambda match: " " * len(match.group(0)), description)
    for bare_cut in CUT_PATTERN.finditer(no_dialogue):
        if bare_cut.start() not in cut_positions:
            raise ValueError(
                f"Cut timestamp {bare_cut.group(0)!r} must begin with [Shot N]; never write a bare timestamp."
            )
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
    allowed_prefixes = SLOT_PREFIXES_1160[section]
    for slot in slots:
        if ":" in slot:
            prefix, value = slot.split(":", 1)
            prefix, value = prefix.strip(), value.strip()
            if not prefix or not value:
                raise ValueError(f"{section} has malformed slot {slot!r}.")
            normalized = prefix.lower() if prefix.isascii() else prefix
            if normalized not in allowed_prefixes:
                raise ValueError(f"{section} has incompatible slot type {prefix!r} in {slot!r}.")
    return slots


def check_1160_slot_bindings(body, section_slots, mode, strict_reference_coverage=False):
    if mode != "ref2va":
        return
    scene_slots = section_slots["SCENE_INSTRUCTION"]
    video_slots = section_slots["VIDEO_INSTRUCTION"]
    audio_slots = section_slots["AUDIO_INSTRUCTION"]
    for kind, raw_index in re.findall(r"<(Picture|Video|Audio) (\d+)>", body):
        index = int(raw_index)
        if kind == "Picture":
            if index < 1:
                raise ValueError(f"<Picture {index}> must be at least 1.")
            if (scene_slots or strict_reference_coverage) and index > len(scene_slots):
                raise ValueError(
                    f"<Picture {index}> exceeds SCENE_INSTRUCTION slot count ({len(scene_slots)})."
                )
        elif kind == "Video":
            if not 1 <= index <= len(video_slots):
                raise ValueError(
                    f"<Video {index}> exceeds VIDEO_INSTRUCTION slot count ({len(video_slots)})."
                )
        elif kind == "Audio":
            if not 1 <= index <= len(audio_slots):
                raise ValueError(
                    f"<Audio {index}> exceeds AUDIO_INSTRUCTION slot count ({len(audio_slots)})."
                )


def parse_1160_segments(prompt, mode, duration):
    if mode in KEYFRAME_MODES:
        raise ValueError(
            f"{mode.upper()} is a native keyframe mode and must not use a [SHOT_START] 1160 wrapper."
        )
    segments = []
    previous_end = 0
    for index, block in enumerate(SEGMENT_PATTERN.finditer(prompt), start=1):
        content = block.group(1)
        if prompt[previous_end:block.start()].strip() or "[SHOT_START]" in content:
            raise ValueError(f"Unmatched segment markers around segment {index}.")
        parts = SECTION_PATTERN.split(content)
        if tuple(parts[1::2]) != SECTIONS_1160:
            raise ValueError(f"Segment {index} needs sections in order: {', '.join(SECTIONS_1160)}.")
        metadata, body, scene, video, audio = parts[::2]
        if UNCOMPILED_AT_SLOT.search(metadata) or UNCOMPILED_AT_SLOT.search(body):
            raise ValueError(
                f"Segment {index} contains uncompiled @slot markers; replace with <Subject N>/<Picture N>/<Audio N> and instruction slots."
            )
        declared = SEGMENT_DURATION_PATTERN.search(metadata)
        seg_duration = duration
        if declared:
            declared_val = float(declared.group(1))
            if declared_val <= 0:
                raise ValueError(f"Segment {index} must declare a positive duration.")
            if duration is not None and declared_val != duration:
                raise ValueError(f"Segment {index} lists {declared.group(1)}s, panel duration is {duration:g}s.")
            if seg_duration is None:
                seg_duration = declared_val
        section_slots = {}
        for section, raw_slots in zip(SECTIONS_1160[1:], (scene, video, audio)):
            section_slots[section] = check_1160_slots(section, raw_slots, mode)
        segments.append((body.strip(), section_slots, seg_duration))
        previous_end = block.end()
    if not segments or prompt[previous_end:].strip():
        raise ValueError("Match each [SHOT_START] with [SHOT_END].")
    return segments


def parse_1160_bodies(prompt, mode, duration):
    return [body for body, _, _ in parse_1160_segments(prompt, mode, duration)]


def check_dialogue_tags(fields, desc_field):
    if ZERO_SPEAKER_TAG.search(fields[desc_field]):
        raise ValueError("Speaker IDs start at (S1); (S0) is not valid.")
    for audio_field in AUDIO_FIELDS:
        if DIALOGUE_TAG.search(fields[audio_field]):
            raise ValueError(
                f"{audio_field} must not contain <d> dialogue tags; keep dialogue inside shot descriptions."
            )
    for match in DIALOGUE_TAG.finditer(fields[desc_field]):
        if not DIALOGUE_LANG.match(match.group(1)):
            raise ValueError("Each <d> block must start with a [Language] tag followed by spoken text.")


def check_body(prompt, mode, duration, strict_reference_coverage=False):
    if CODE_FENCE.search(prompt):
        raise ValueError("Do not wrap the H3 prompt in markdown code blocks (```).")
    _, fields_text, expected_shot = split_mode_header(prompt, mode, duration)
    fields = parse_fields(fields_text, mode)
    no_dialogue_body = DIALOGUE_TAG.sub("", fields_text)
    if WEIGHT_SYNTAX.search(no_dialogue_body):
        raise ValueError("MiniMax H3 does not accept bracket weight syntax such as (word:1.5).")
    check_dialogue_tags(fields, DESCRIPTION_FIELDS[mode])
    if strict_reference_coverage and mode != "ref2va":
        raise ValueError("--strict-reference-coverage applies only to Ref2VA.")
    if mode == "ref2va":
        check_ref2va_summary(fields["summary"])
        check_retention_markers(fields["retention_analysis"])
        if strict_reference_coverage:
            check_reference_coverage(fields)
    elif mode == "t2va" and REFERENCE_TAG.search(fields_text):
        raise ValueError("T2VA uses a text-only body. Choose a reference mode for reference tags.")
    elif mode in KEYFRAME_MODES:
        max_pic = 2 if mode == "fl2va" else 1
        for kind, raw_index in REFERENCE_TAG.findall(fields_text):
            index = int(raw_index)
            if kind != "Picture":
                raise ValueError(f"{mode.upper()} supports keyframe Picture references only, not <{kind} {index}>.")
            if not 1 <= index <= max_pic:
                raise ValueError(f"{mode.upper()} allows Picture index 1..{max_pic}, got <Picture {index}>.")
        for raw_index in re.findall(r"\bPicture\s+(\d+)\b", fields_text):
            index = int(raw_index)
            if not 1 <= index <= max_pic:
                raise ValueError(f"{mode.upper()} allows Picture index 1..{max_pic}, got Picture {index}.")
    shot_count = check_shots(fields[DESCRIPTION_FIELDS[mode]], mode, duration)
    if expected_shot is not None and shot_count != expected_shot:
        raise ValueError(
            f"{mode.upper()} header references Shot {expected_shot}, but description has {shot_count} shot(s)."
        )
    return shot_count


def parse_asset_counts(raw):
    """Counts of actually enabled source inputs, in their own categories."""
    text = str(raw).strip()
    counts = None
    try:
        counts = json.loads(text)
    except json.JSONDecodeError:
        if text.startswith("{") and text.endswith("}"):
            quoted = re.sub(r"([,{]\s*)([A-Za-z]+)\s*:", r'\1"\2":', text)
            try:
                counts = json.loads(quoted)
            except json.JSONDecodeError:
                counts = None
        elif "=" in text:
            parts = [part.strip() for part in text.split(",") if part.strip()]
            parsed = {}
            for part in parts:
                if "=" not in part:
                    parsed = None
                    break
                key, value = (piece.strip() for piece in part.split("=", 1))
                if not value.isdigit():
                    parsed = None
                    break
                parsed[key] = int(value)
            counts = parsed
        elif "," in text:
            parts = [part.strip() for part in text.split(",")]
            if len(parts) == 3 and all(part.isdigit() for part in parts):
                counts = dict(zip(("Picture", "Video", "Audio"), (int(p) for p in parts)))
    if (not isinstance(counts, dict) or set(counts) != {"Picture", "Video", "Audio"}
            or any(type(value) is not int or value < 0 for value in counts.values())):
        raise ValueError(
            '--asset-counts must be a JSON object (e.g. \'{"Picture":1,"Video":0,"Audio":0}\') '
            "or Picture=1,Video=0,Audio=0 / 1,0,0 with nonnegative integers."
        )
    return counts


def check_input_limits(body, asset_counts=None, max_body_chars=None, mode=None):
    if max_body_chars is not None and len(body) > max_body_chars:
        raise ValueError(f"Model body has {len(body)} characters; selected limit is {max_body_chars}.")
    if asset_counts is not None:
        if mode in KEYFRAME_MODES:
            required_pictures = 2 if mode == "fl2va" else 1
            if asset_counts["Picture"] < required_pictures:
                raise ValueError(
                    f"{mode.upper()} requires at least {required_pictures} Picture input(s), "
                    f"got {asset_counts['Picture']}."
                )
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
        segments = (
            parse_1160_segments(prompt, args.mode, args.duration)
            if wrapped
            else [(prompt, None, args.duration)]
        )
        asset_counts = parse_asset_counts(args.asset_counts) if args.asset_counts is not None else None
        if asset_counts is not None and len(segments) != 1:
            raise ValueError("--asset-counts applies to one segment; check segments separately.")
        shot_count = 0
        for body, section_slots, seg_duration in segments:
            shot_count += check_body(body, args.mode, seg_duration,
                                      strict_reference_coverage=args.strict_reference_coverage)
            check_input_limits(body, asset_counts, args.max_body_chars, mode=args.mode)
            if section_slots is not None:
                check_1160_slot_bindings(
                    body, section_slots, args.mode,
                    strict_reference_coverage=args.strict_reference_coverage,
                )
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(
        f"H3 {args.mode}: {len(segments)} segment(s), {len(MODE_FIELDS[args.mode])} fields per segment, "
        f"{shot_count} shot(s)."
    )


if __name__ == "__main__":
    main()
