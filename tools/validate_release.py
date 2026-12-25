#!/usr/bin/env python3
"""Release checks for mod files, descriptors and optional local vanilla references."""
from pathlib import Path
import re
import struct
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MOD = ROOT / "mod"
errors: list[str] = []


def check(label: str, passed: bool) -> None:
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed:
        errors.append(label)


def simple_field(text: str, name: str) -> str | None:
    match = re.search(rf'(?m)^\s*{re.escape(name)}\s*=\s*"([^"\\]*)"\s*$', text)
    return match.group(1) if match else None


def block_field(block: str, name: str) -> str | None:
    match = re.search(rf'(?m)^\s*{re.escape(name)}\s*=\s*(?:"([^"]+)"|([^\s{{}}#]+))', block)
    return (match.group(1) or match.group(2)) if match else None


def blocks(text: str, keyword: str) -> list[str]:
    """Extract line-level Clausewitz blocks, respecting quoted strings and comments."""
    found = []
    pattern = re.compile(rf"(?m)^\s*{re.escape(keyword)}\s*=\s*\{{")
    for match in pattern.finditer(text):
        start = text.find("{", match.start())
        depth = 0
        quoted = escaped = comment = False
        for i in range(start, len(text)):
            char = text[i]
            if comment:
                if char == "\n":
                    comment = False
                continue
            if quoted:
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == '"':
                    quoted = False
                continue
            if char == "#":
                comment = True
            elif char == '"':
                quoted = True
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth == 0:
                    found.append(text[match.start():i + 1])
                    break
        else:
            raise ValueError(f"unbalanced {keyword} block at offset {match.start()}")
    return found


# Descriptor consistency and version-derived paths.
external = (ROOT / "Lans_Arsenal_LAS.mod").read_text(encoding="utf-8-sig")
internal = (MOD / "descriptor.mod").read_text(encoding="utf-8-sig")
shared = ("name", "version", "supported_version", "picture")
for key in shared:
    a, b = simple_field(external, key), simple_field(internal, key)
    check(f"descriptor {key} matches", bool(a and a == b))
ext_tags = re.search(r"(?ms)^\s*tags\s*=\s*\{(.*?)^\s*\}", external)
int_tags = re.search(r"(?ms)^\s*tags\s*=\s*\{(.*?)^\s*\}", internal)
tags_a = tuple(re.findall(r'"([^"\\]+)"', ext_tags.group(1))) if ext_tags else ()
tags_b = tuple(re.findall(r'"([^"\\]+)"', int_tags.group(1))) if int_tags else ()
check("descriptor tags match and are unique", bool(tags_a) and tags_a == tags_b and len(tags_a) == len(set(tags_a)))
version = simple_field(external, "version")
valid_version = bool(version and re.fullmatch(r"\d+\.\d+\.\d+", version))
check("version is MAJOR.MINOR.PATCH", valid_version)
folder = f"Lans_Arsenal_LAS_v{version}" if valid_version else ""
check("external descriptor path matches version-derived folder", simple_field(external, "path") == f"mod/{folder}")
check("matching release notes exist", bool(valid_version and (ROOT / f"releases/v{version}.md").is_file()))

# Package contract and release workflow/tag alignment.
package = (ROOT / "tools/package.py").read_text(encoding="utf-8-sig")
workflow = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8-sig")
check("package derives version from external descriptor", 'VERSION = str(external["version"])' in package)
check("package compares all shared metadata", all(key in package for key in shared + ("tags",)) and "disagree on" in package)
check("package rejects release tag/version mismatch", "LAS_RELEASE_TAG" in package and "does not match descriptor version" in package)
check("package validates ZIP CRC and duplicate members", "archive.testzip()" in package and "duplicate archive member names" in package)
check("release workflow runs only on marked main commits", "branches:" in workflow and "startsWith(github.event.head_commit.message, '[release]')" in workflow)
check("release workflow derives tag from descriptor version", ('TAG=\"v' + chr(36) + '{VERSION}\"') in workflow and "tag_name:" in workflow)
check("release workflow targets the triggering commit and fails on missing asset", "target_commitish:" in workflow and "github.sha" in workflow and "fail_on_unmatched_files: true" in workflow)
check("release workflow has contents:write permission", re.search(r"(?m)^\s*contents:\s*write\s*$", workflow) is not None)

# Tier-specific registrations and native regular/big-nuke sources.
particle_path = MOD / "gfx/entities/zz_lan_arsenal_particles.gfx"
entity_path = MOD / "gfx/entities/zz_lan_nuclear_blast_entities.asset"
particle_text = particle_path.read_text(encoding="utf-8-sig")
entity_text = entity_path.read_text(encoding="utf-8-sig")
expected = {
    "pure_fission": ("nuke_file", "nuke_top_file", "nuke_mesh", "1.00"),
    "thermonuclear": ("nuke_big_file", "nuke_big_top_file", "nuke_big_mesh", "3.00"),
    "tsar_bomba": ("nuke_big_file", "nuke_big_top_file", "nuke_big_mesh", "8.00"),
    "antimatter": ("nuke_big_file", "nuke_big_top_file", "nuke_big_mesh", "12.00"),
}
try:
    particle_blocks = blocks(particle_text, "pdxparticle")
    entity_blocks = blocks(entity_text, "entity")
    check("exactly eight distinct L.A.S. particle handles are registered", len(particle_blocks) == 8 and len({block_field(b, "name") for b in particle_blocks}) == 8)
    check("exactly four distinct L.A.S. entities are defined", len(entity_blocks) == 4 and len({block_field(b, "name") for b in entity_blocks}) == 4)
    pmap = {block_field(b, "name"): b for b in particle_blocks}
    emap = {block_field(b, "name"): b for b in entity_blocks}
    for tier, (main_type, top_type, mesh, scale) in expected.items():
        main_name, top_name = f"lan_{tier}_nuke_particle", f"lan_{tier}_nuke_top_particle"
        main = pmap.get(main_name, "")
        top = pmap.get(top_name, "")
        check(f"{tier}: correct main particle type and multiplier", block_field(main, "type") == main_type and block_field(main, "scale") == scale)
        check(f"{tier}: correct upper particle type and multiplier", block_field(top, "type") == top_type and block_field(top, "scale") == scale)
        entity_name = f"lan_{tier}_nuke_entity"
        entity = emap.get(entity_name, "")
        check(f"{tier}: correct entity mesh and tier scale", block_field(entity, "pdxmesh") == mesh and block_field(entity, "scale") == scale)
        refs = set(re.findall(r'\bparticle\s*=\s*"([^"]+)"', entity))
        check(f"{tier}: entity emits both tier particle registrations", refs == {main_name, top_name})
        if tier != "pure_fission":
            expected_light = f"lan_{tier}_nuke_big_light"
            check(f"{tier}: native big-nuke flash sound and later flash light retained", "nuke_big_light_flash" in entity and "nuke_flash" in entity)
            check(f"{tier}: tier-specific scaled initial flash light attached", re.search(rf"\blight\s*=\s*{re.escape(expected_light)}\b", entity) is not None)
        sound_name = f"lan_arsenal_sfx_{tier}"
        entity_events = blocks(entity, "event")
        check(f"{tier}: tier-specific detonation sound is on the 0.5-second event", any(block_field(event, "time") == "0.5" and sound_name in event for event in entity_events))
except (OSError, ValueError) as exc:
    check(f"tier visual source blocks are parseable: {exc}", False)

# L.A.S.-specific large-nuke initial flash lights.
light_path = MOD / "gfx/entities/zz_lan_arsenal_nuke_lights.asset"
light_text = light_path.read_text(encoding="utf-8-sig")
try:
    light_blocks = blocks(light_text, "light")
    light_map = {block_field(b, "name"): b for b in light_blocks}
    light_profiles = {
        "thermonuclear": ("lan_thermonuclear_nuke_big_light", "270", "240"),
        "tsar_bomba": ("lan_tsar_bomba_nuke_big_light", "720", "640"),
        "antimatter": ("lan_antimatter_nuke_big_light", "1080", "960"),
    }
    check("exactly three L.A.S. big-nuke light definitions exist", len(light_blocks) == 3 and len(light_map) == 3)
    for tier, (light_name, radius, falloff) in light_profiles.items():
        light_block = light_map.get(light_name, "")
        check(f"{tier}: custom initial flash light scales radius/falloff", block_field(light_block, "radius") == radius and block_field(light_block, "falloff") == falloff)
        entity_block = next((b for b in entity_blocks if block_field(b, "name") == f"lan_{tier}_nuke_entity"), "")
        check(f"{tier}: entity points to its custom initial flash light", re.search(rf"\blight\s*=\s*{re.escape(light_name)}\b", entity_block) is not None)
except (OSError, ValueError) as exc:
    check(f"L.A.S. initial flash lights are parseable: {exc}", False)

# Optional local vanilla graphics reference. Game files are not stored in the repository.
gfx_reference = ROOT / "reference/vanilla/gfx.zip"
if gfx_reference.is_file():
    try:
        with zipfile.ZipFile(gfx_reference) as archive:
            nuke_asset = archive.read("entities/nuke.asset").decode("utf-8-sig")
            nuke_gfx = archive.read("entities/nuke.gfx").decode("utf-8-sig")
            particle_registrations = archive.read("entities/particles.gfx").decode("utf-8-sig")
            big_main = archive.read("particles/environment/nuke_big.asset").decode("utf-8-sig")
            big_top = archive.read("particles/environment/nuke_big_top.asset").decode("utf-8-sig")
        check("vanilla big-nuke entity/mesh exists", 'name = "nuke_big_entity"' in nuke_asset and 'name = "nuke_big_mesh"' in nuke_gfx)
        check("vanilla big-nuke particle handles are registered", 'name = "nuke_big_particle"' in particle_registrations and 'name = "nuke_big_top_particle"' in particle_registrations)
        check("vanilla big-nuke particle source assets exist", 'name="nuke_big_file"' in big_main and 'name="nuke_big_top_file"' in big_top)
        check("vanilla big-nuke source uses larger shockwave/cloud structures", "size={ 300,grow 0 }" in big_main and "sphere_emitter_radius={ 10.000 5.000 }" in big_top)
    except (OSError, KeyError, zipfile.BadZipFile, UnicodeDecodeError) as exc:
        check(f"optional vanilla graphics reference archive is readable: {exc}", False)
else:
    print("SKIP — optional local vanilla graphics archive is not present")

# Check L.A.S. raid definitions whether or not a local vanilla archive is available.
raids = (MOD / "common/raids/lan_nuclear_arsenal_raids.txt").read_text(encoding="utf-8-sig")
own_launches = re.findall(r"launch_nuke\s*=\s*\{([^}]*)\}", raids, re.S)
check("all 12 L.A.S. launch_nuke calls retain the native parameter trio", len(own_launches) == 12 and all(all(token in block for token in ("province = var:ROOT.target_province", "use_nuke = no", "nuke_type = nuclear_bomb")) for block in own_launches))
modifier_refs = set(re.findall(r"\bmodifier\s*=\s*([A-Za-z0-9_]+)", raids))
check("raid references use the expected base-game fallout modifiers", modifier_refs == {"fallout_atomic", "fallout_thermonuclear"})

# Optional local vanilla raid reference.
raids_reference = ROOT / "reference/vanilla/raids.zip"
if raids_reference.is_file():
    try:
        with zipfile.ZipFile(raids_reference) as archive:
            vanilla_raids = archive.read("raids/nuclear_raids.txt").decode("utf-8-sig")
        vanilla_launches = re.findall(r"launch_nuke\s*=\s*\{([^}]*)\}", vanilla_raids, re.S)
        check("vanilla nuclear raid demonstrates nested launch_nuke nuke_type", any("nuke_type = thermonuclear_bomb" in block for block in vanilla_launches))
    except (OSError, KeyError, zipfile.BadZipFile, UnicodeDecodeError) as exc:
        check(f"optional vanilla raid reference archive is readable: {exc}", False)
else:
    print("SKIP — optional local vanilla raid archive is not present")

compatibility = (ROOT / "docs/COMPATIBILITY.md").read_text(encoding="utf-8-sig")
check("compatibility notes identify base-game fallout modifier provenance", "common/dynamic_modifiers/wuw_dynamic_modifiers.txt" in compatibility and "1.20.2.1" in compatibility)

# Tier-specific soundeffect profiles and no result-menu sound hooks.
sound_asset_text = (MOD / "sound/lan_arsenal_blast.asset").read_text(encoding="utf-8-sig")
soundeffect_blocks = blocks(sound_asset_text, "soundeffect")
soundeffect_map = {block_field(b, "name"): b for b in soundeffect_blocks}
sound_profiles = {
    "pure_fission": ("falloff_nuke", "0.28"),
    "thermonuclear": ("falloff_100", "0.42"),
    "tsar_bomba": ("falloff_100", "0.68"),
    "antimatter": ("falloff_100", "0.90"),
}
check("eight unique detonation and result-menu soundeffects are defined", len(soundeffect_blocks) == 8 and len(soundeffect_map) == 8)
for tier, (falloff, volume) in sound_profiles.items():
    sound_name = f"lan_arsenal_sfx_{tier}"
    sound_block = soundeffect_map.get(sound_name, "")
    check(f"{tier}: soundeffect uses 3D playback and correct falloff/volume", block_field(sound_block, "is3d") == "yes" and block_field(sound_block, "falloff") == falloff and block_field(sound_block, "volume") == volume and "lan_arsenal_blast_source" in sound_block)
expected_menu_sfx = {
    "lan_arsenal_menu_sfx_pure_fission",
    "lan_arsenal_menu_sfx_thermonuclear",
    "lan_arsenal_menu_sfx_tsar_bomba",
    "lan_arsenal_menu_sfx_antimatter",
}
menu_sfx = {name: block for name, block in soundeffect_map.items() if name in expected_menu_sfx}
check("four non-positional result-menu soundeffects use the L.A.S. WAV", len(menu_sfx) == 4 and all(block_field(block, "is3d") == "no" and "lan_arsenal_blast_source" in block for block in menu_sfx.values()))
outcome_sounds = re.findall(r"\bcustom_sound\s*=\s*([A-Za-z0-9_]+)", raids)
check("all 12 successful raid outcomes reference the four menu soundeffects", len(outcome_sounds) == 12 and set(outcome_sounds) == expected_menu_sfx)

# Verify WAV container metadata without making a claim about audible playback.
try:
    wav = (MOD / "sound/lan_arsenal_blast.wav").read_bytes()
    fmt = wav.index(b"fmt ")
    fmt_size = struct.unpack_from("<I", wav, fmt + 4)[0]
    audio_format, channels, rate, _, _, bits = struct.unpack_from("<HHIIHH", wav, fmt + 8)
    check("custom impact WAV is RIFF/WAVE", wav[:4] == b"RIFF" and wav[8:12] == b"WAVE")
    check("custom WAV is stereo 44.1 kHz 32-bit float", fmt_size >= 16 and audio_format == 3 and channels == 2 and rate == 44100 and bits == 32)
except (OSError, ValueError, struct.error) as exc:
    check(f"custom impact WAV header is readable: {exc}", False)

if errors:
    print(f"\n{len(errors)} release validation error(s).", file=sys.stderr)
    raise SystemExit(1)
print("\nRelease-specific static validation passed. Runtime audio and rendered visuals remain observations, not static-test claims.")
