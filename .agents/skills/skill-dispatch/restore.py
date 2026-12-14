"""Restore pinned upstream skill files outside the Codex discovery directory."""
import json
from pathlib import Path
import shutil
import tempfile
import zipfile

catalog = json.loads(Path(__file__).with_name("catalog.json").read_text(encoding="utf8"))
target = Path.home() / ".codex" / "skill-library"
if target.exists():
    raise SystemExit(f"Library already exists: {target}")
target.parent.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
    stage = Path(tmp) / "library"
    for key, source in catalog["sources"].items():
        archive = Path(__file__).with_name(key + ".zip")
        with zipfile.ZipFile(archive) as z:
            prefix = z.namelist()[0].split("/")[0] + "/"
            for entry in catalog["entries"].values():
                if entry["source"] != key:
                    continue
                folder = entry["path"] + "/"
                for member in z.infolist():
                    if member.is_dir() or not member.filename.startswith(prefix + folder):
                        continue
                    out = (stage / member.filename[len(prefix):]).resolve()
                    if not out.is_relative_to(stage.resolve()):
                        raise ValueError("Invalid archive path")
                    out.parent.mkdir(parents=True, exist_ok=True)
                    with z.open(member) as src, out.open("wb") as dst:
                        shutil.copyfileobj(src, dst)
                if not (stage / folder / "SKILL.md").is_file():
                    raise ValueError(folder)
    stage.rename(target)
print(target)
