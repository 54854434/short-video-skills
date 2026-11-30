"""Check a MiniMax H3 model body or a complete 1160 prompt for T2VA or Ref2VA."""

import argparse
import json
from itertools import zip_longest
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
SEGMENT_DURATION_PATTERN = re.compile(r"(?m)^\*\*时长\*\*[：:][ \t]*(\d+(?:\.\d+)?)[ \t]*秒[ \t]*$")
SLOT_SECTIONS = dict(zip(SECTIONS_1160[1:], ("Picture", "Video", "Audio")))
SLOT_KINDS = {
    "角色": "Picture", "场景": "Picture", "道具": "Picture", "分镜": "Picture",
    "其他": "Picture", "视频": "Video", "音频": "Audio", "音色": "Audio",
    "音效": "Audio", "音乐": "Audio",
}
SLOT_TYPES = {"scene": "场景", "character": "角色", "prop": "道具", "video": "视频", "audio": "音频"}
SLOT_NAME_PATTERN = re.compile(r"(" + "|".join(SLOT_KINDS) + r")[A-Z]+")
REFERENCE_PATTERN = re.compile(r"<(Picture|Video|Audio)\s+(\d+)>", re.IGNORECASE)
DIRECTOR_HEADING_PATTERN = re.compile(
    r"(?im)^[ \t]*(?:#{1,6}[ \t]+)?(?:ENVIRONMENTAL STATE CONTINUITY"
    r"(?:[ \t]*[-–—][ \t]*CRITICAL)?|PERFORMANCE AND DIALOGUE)[ \t]*:?[ \t]*$"
)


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


def normalize_slot(slot):
    category, sep, name = slot.partition(":")
    if sep:
        category = SLOT_TYPES.get(category, category)
        if category in SLOT_TYPES.values() and re.fullmatch(r"[A-H]", name):
            name = category + name
    else:
        name = category

    match = SLOT_NAME_PATTERN.fullmatch(name)
    if not match:
        raise ValueError(f"Invalid 1160 slot name: {slot!r}. Copy the configured slot name.")
    prefix = match[1]
    if sep and category != prefix and not (category == "音频" and SLOT_KINDS[prefix] == "Audio"):
        raise ValueError(f"Slot type does not match its name: {slot!r}.")
    return SLOT_KINDS[prefix], name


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

    names = []
    for slot in slots:
        kind, name = normalize_slot(slot)
        if kind != SLOT_SECTIONS[section]:
            raise ValueError(f"{section} cannot contain {kind} slot {slot!r}.")
        if name in names:
            raise ValueError(f"{section} repeats slot {name}.")
        names.append(name)
    return names


def parse_1160_bodies(prompt, mode, duration):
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
        declared = SEGMENT_DURATION_PATTERN.search(metadata)
        segment_duration = duration
        if declared:
            declared_duration = float(declared[1])
            if not math.isfinite(declared_duration) or declared_duration <= 0:
                raise ValueError(f"Segment {index} needs a positive duration.")
            if duration is not None and declared_duration != duration:
                raise ValueError(f"Segment {index} lists {declared[1]}s, panel duration is {duration:g}s.")
            segment_duration = declared_duration
        slots = {
            kind: check_1160_slots(section, raw, mode)
            for (section, kind), raw in zip(SLOT_SECTIONS.items(), (scene, video, audio))
        }
        segments.append((body.strip(), segment_duration, slots))
        previous_end = block.end()
    if not segments or prompt[previous_end:].strip():
        raise ValueError("Match each [SHOT_START] with [SHOT_END].")
    return segments


def read_binding_rows(rows, label):
    if not isinstance(rows, list):
        raise ValueError(f"{label} must be an array of bindings.")
    result = {kind: [] for kind in SLOT_SECTIONS.values()}
    for row in rows:
        if not isinstance(row, dict) or not all(
            isinstance(row.get(key), str) and row[key].strip() for key in ("slot", "name", "file")
        ):
            raise ValueError(f"{label} bindings need nonempty slot, name and file strings.")
        kind, slot = normalize_slot(row["slot"])
        if any(entry[0] == slot for entry in result[kind]):
            raise ValueError(f"{label} repeats slot {slot}.")
        result[kind].append((slot, row["name"], row["file"]))
    return result


def compare_bindings(record, slots):
    if not isinstance(record, dict):
        raise ValueError("Each bindings record needs planned and loaded arrays.")
    planned = read_binding_rows(record.get("planned"), "planned")
    loaded = read_binding_rows(record.get("loaded"), "loaded")
    for kind, expected in planned.items():
        if slots is not None and slots[kind] != [row[0] for row in expected[:len(slots[kind])]]:
            raise ValueError(f"Planned {kind} slots do not match the 1160 slot order.")
        for index, (wanted, actual) in enumerate(zip_longest(expected, loaded[kind]), start=1):
            if wanted != actual:
                raise ValueError(
                    f"Loaded {kind} {index} differs from the plan or is out of order: "
                    f"expected {wanted}, got {actual}."
                )
    return loaded


def check_body(prompt, mode, duration, references=None):
    fields = parse_fields(prompt, mode)
    heading = DIRECTOR_HEADING_PATTERN.search(prompt)
    if heading:
        raise ValueError(f"Keep the director heading {heading[0].strip()!r} outside the model body.")

    tags = list(REFERENCE_PATTERN.finditer(prompt))
    if mode == "t2va" and (tags or (references is not None and any(references.values()))):
        raise ValueError("T2VA uses a text-only body. Choose a reference mode for asset tags or bindings.")
    for tag in tags:
        kind = tag[1].capitalize()
        number = int(tag[2])
        if number < 1:
            raise ValueError(f"{tag[0]} must use a positive reference number.")
        if references is not None and number > len(references[kind]):
            raise ValueError(f"{tag[0]} exceeds the {len(references[kind])} {kind} slot(s) for this segment.")
    return check_shots(fields[DESCRIPTION_FIELDS[mode]], mode, duration)


def check_prompt(prompt, mode, duration=None, bindings=None):
    prompt = prompt.strip()
    wrapped = prompt.startswith("[SHOT_START]")
    segments = parse_1160_bodies(prompt, mode, duration) if wrapped else [(prompt, duration, None)]
    if bindings is not None and (not isinstance(bindings, list) or len(bindings) != len(segments)):
        raise ValueError("Provide one bindings record per segment.")
    shot_count = 0
    for index, (body, segment_duration, slots) in enumerate(segments):
        try:
            references = compare_bindings(bindings[index], slots) if bindings is not None else slots
            shot_count += check_body(body, mode, segment_duration, references)
        except ValueError as error:
            raise ValueError(f"Segment {index + 1}: {error}") from error
    return len(segments), shot_count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prompt", type=Path)
    parser.add_argument("--mode", choices=MODE_FIELDS, required=True)
    parser.add_argument("--duration", type=float)
    parser.add_argument("--bindings", type=Path, help="Optional JSON comparing planned and loaded 1160 bindings.")
    args = parser.parse_args()
    if args.duration is not None and (not math.isfinite(args.duration) or args.duration <= 0):
        parser.error("--duration must be a positive number of seconds.")
    try:
        prompt = args.prompt.read_text(encoding="utf-8-sig")
        bindings = json.loads(args.bindings.read_text(encoding="utf-8-sig")) if args.bindings else None
        if args.bindings and not isinstance(bindings, list):
            raise ValueError("The bindings file must contain a JSON array.")
        segment_count, shot_count = check_prompt(prompt, args.mode, args.duration, bindings)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(
        f"H3 {args.mode}: {segment_count} segment(s), {len(MODE_FIELDS[args.mode])} fields per segment, "
        f"{shot_count} shot(s)."
    )


if __name__ == "__main__":
    main()
