"""Build a reproducible Claude upload from the single public skill."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

root = Path(__file__).resolve().parent
name = "write-in-your-voice"
entry = f"{name}/SKILL.md"
data = (root / "skills" / entry).read_bytes()
start, header, body = data.decode("utf-8").split("---", 2)
fields = dict(line.split(": ", 1) for line in header.strip().splitlines())
if start or fields.get("name") != name or not body.strip():
    raise ValueError("Check the skill name and Markdown body")
description = fields.get("description", "").strip()
if not 1 <= len(description) <= 1024 or ": " in description:
    raise ValueError("Expected a plain, single-line description of up to 1024 characters")
target = root / f"{name}.zip"
with ZipFile(target, "w") as archive:
    item = ZipInfo(entry)
    item.create_system = 3
    item.external_attr = 0o100644 << 16
    archive.writestr(item, data, compress_type=ZIP_DEFLATED)
with ZipFile(target) as archive:
    if archive.namelist() != [entry] or archive.read(entry) != data:
        raise ValueError("Package verification failed")
print(f"Verified {target.name}")
