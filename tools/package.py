#!/usr/bin/env python3
"""Build and verify the installable L.A.S. package from descriptor metadata."""
from hashlib import sha256
from pathlib import Path, PurePosixPath
import os
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MOD = ROOT / "mod"
DIST = ROOT / "dist"
EXTERNAL_DESCRIPTOR = ROOT / "Lans_Arsenal_LAS.mod"
INTERNAL_DESCRIPTOR = MOD / "descriptor.mod"
FOLDER_PREFIX = "Lans_Arsenal_LAS_v"


def fail(message: str) -> None:
    print(f"Cannot package: {message}", file=sys.stderr)
    raise SystemExit(1)


def scalar(text: str, key: str) -> str:
    match = re.search(rf'(?m)^\s*{re.escape(key)}\s*=\s*"([^"\\]*)"\s*$', text)
    if not match:
        fail(f"descriptor is missing a simple quoted {key!r} field")
    return match.group(1)


def tags(text: str) -> tuple[str, ...]:
    match = re.search(r"(?ms)^\s*tags\s*=\s*\{(.*?)^\s*\}", text)
    if not match:
        fail("descriptor is missing its tags block")
    values = tuple(re.findall(r'"([^"\\]+)"', match.group(1)))
    if not values or len(values) != len(set(values)):
        fail("descriptor tags must be non-empty and unique")
    return values


def descriptor_data(path: Path) -> dict[str, object]:
    if not path.is_file():
        fail(f"required descriptor is missing: {path.relative_to(ROOT)}")
    text = path.read_text(encoding="utf-8-sig")
    return {
        "name": scalar(text, "name"),
        "version": scalar(text, "version"),
        "supported_version": scalar(text, "supported_version"),
        "picture": scalar(text, "picture"),
        "tags": tags(text),
        "path": scalar(text, "path") if re.search(r"(?m)^\s*path\s*=", text) else None,
    }


external = descriptor_data(EXTERNAL_DESCRIPTOR)
internal = descriptor_data(INTERNAL_DESCRIPTOR)
shared_keys = ("name", "version", "supported_version", "picture", "tags")
for key in shared_keys:
    if external[key] != internal[key]:
        fail(f"external and internal descriptors disagree on {key}: {external[key]!r} != {internal[key]!r}")

VERSION = str(external["version"])
if not re.fullmatch(r"\d+\.\d+\.\d+", VERSION):
    fail(f"version must use MAJOR.MINOR.PATCH form, got {VERSION!r}")
FOLDER = f"{FOLDER_PREFIX}{VERSION}"
EXPECTED_EXTERNAL_PATH = f"mod/{FOLDER}"
if external["path"] != EXPECTED_EXTERNAL_PATH:
    fail(f"external descriptor path must be {EXPECTED_EXTERNAL_PATH!r}, got {external['path']!r}")

def descriptor_data_from_bytes(data: bytes) -> dict[str, object]:
    text = data.decode("utf-8-sig")
    return {
        "name": scalar(text, "name"),
        "version": scalar(text, "version"),
        "supported_version": scalar(text, "supported_version"),
        "picture": scalar(text, "picture"),
        "tags": tags(text),
        "path": scalar(text, "path") if re.search(r"(?m)^\s*path\s*=", text) else None,
    }


# Release workflow sets this variable so a tag can never package a different version.
release_tag = os.environ.get("LAS_RELEASE_TAG", "").strip()
if release_tag and release_tag != f"v{VERSION}":
    fail(f"release tag {release_tag!r} does not match descriptor version v{VERSION}")

picture = str(external["picture"])
if not picture or PurePosixPath(picture).is_absolute() or ".." in PurePosixPath(picture).parts:
    fail(f"unsafe descriptor picture path: {picture!r}")

required_assets = [MOD / "sound/lan_arsenal_blast.wav", MOD / picture]
missing = [str(path.relative_to(ROOT)) for path in required_assets if not path.is_file()]
if missing:
    fail("required binary assets are missing: " + ", ".join(missing))

if not EXTERNAL_DESCRIPTOR.is_file():
    fail("external .mod descriptor is missing")

DIST.mkdir(exist_ok=True)
OUT = DIST / f"{FOLDER}.zip"
files = sorted(path for path in MOD.rglob("*") if path.is_file())
if not files:
    fail("mod directory contains no files")
for path in files:
    if path.is_symlink():
        fail(f"symbolic links are not allowed in the package: {path.relative_to(ROOT)}")

with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED, compresslevel=8) as archive:
    for path in files:
        relative_path = PurePosixPath(path.relative_to(MOD).as_posix())
        if relative_path.is_absolute() or ".." in relative_path.parts:
            fail(f"unsafe archive path: {relative_path}")
        archive_name = (PurePosixPath(FOLDER) / relative_path).as_posix()
        archive.write(path, archive_name)
    archive.write(EXTERNAL_DESCRIPTOR, f"{FOLDER}.mod")

required_members = {
    f"{FOLDER}/descriptor.mod",
    f"{FOLDER}/{picture}",
    f"{FOLDER}/sound/lan_arsenal_blast.wav",
    f"{FOLDER}.mod",
}
expected_top_level = {FOLDER, f"{FOLDER}.mod"}
try:
    with zipfile.ZipFile(OUT, "r") as archive:
        members = archive.namelist()
        member_set = set(members)
        missing_members = sorted(required_members - member_set)
        if missing_members:
            fail("package is missing required members: " + ", ".join(missing_members))
        if len(members) != len(member_set):
            fail("duplicate archive member names were found")
        top_level = {member.split("/", 1)[0] for member in members}
        if top_level != expected_top_level:
            fail(f"archive root mismatch; expected {sorted(expected_top_level)}, found {sorted(top_level)}")
        corrupt_member = archive.testzip()
        if corrupt_member is not None:
            fail(f"ZIP CRC verification failed for {corrupt_member}")
        packaged_external = descriptor_data_from_bytes(archive.read(f"{FOLDER}.mod"))
        packaged_internal = descriptor_data_from_bytes(archive.read(f"{FOLDER}/descriptor.mod"))
        for key in shared_keys:
            if packaged_external[key] != external[key] or packaged_internal[key] != internal[key]:
                fail(f"packaged descriptor metadata changed unexpectedly: {key}")
        if packaged_external["path"] != EXPECTED_EXTERNAL_PATH:
            fail("packaged external descriptor path does not match the archive folder")
except (OSError, zipfile.BadZipFile, UnicodeDecodeError) as exc:
    fail(f"package verification failed: {exc}")


digest = sha256(OUT.read_bytes()).hexdigest()
print(f"Verified package: {OUT} ({OUT.stat().st_size} bytes)")
print(f"Version: {VERSION}")
print(f"SHA-256: {digest}")
