#!/usr/bin/env python3
"""Core L.A.S. source consistency checks; not a full Clausewitz parser."""
from pathlib import Path
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
MOD = ROOT / "mod"
errors: list[str] = []


def check(label: str, passed: bool) -> None:
    print(("PASS" if passed else "FAIL") + " — " + label)
    if not passed:
        errors.append(label)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def extract_block(source: str, marker: str, start_at: int = 0) -> str:
    start = source.find(marker, start_at)
    if start < 0:
        raise ValueError(f"missing block: {marker}")
    opening = source.find("{", start)
    if opening < 0:
        raise ValueError(f"missing opening brace: {marker}")
    depth = 0
    quoted = escaped = comment = False
    for index in range(opening, len(source)):
        char = source[index]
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
                return source[start:index + 1]
    raise ValueError(f"unbalanced block: {marker}")


def line_blocks(source: str, keyword: str) -> list[str]:
    pattern = re.compile(rf"(?m)^\s*{re.escape(keyword)}\s*=\s*\{{")
    return [extract_block(source, match.group(0), match.start()) for match in pattern.finditer(source)]


def field(block: str, name: str) -> str | None:
    match = re.search(rf'(?<![A-Za-z0-9_]){re.escape(name)}\s*=\s*(?:"([^"]+)"|([^\s{{}}#]+))', block)
    return (match.group(1) or match.group(2)) if match else None


def brace_check(path: Path) -> None:
    source = read(path)
    depth = 0
    quoted = escaped = comment = False
    for line_no, line in enumerate(source.splitlines(), 1):
        for char in line:
            if comment:
                break
            if quoted:
                if escaped:
                    escaped = False
                elif char == "\\":
                    escaped = True
                elif char == '"':
                    quoted = False
            elif char == "#":
                comment = True
            elif char == '"':
                quoted = True
            elif char == "{":
                depth += 1
            elif char == "}":
                depth -= 1
                if depth < 0:
                    errors.append(f"{path.relative_to(ROOT)}: unexpected closing brace at line {line_no}")
                    depth = 0
        comment = False
    if quoted:
        errors.append(f"{path.relative_to(ROOT)}: unterminated quoted string")
    if depth:
        errors.append(f"{path.relative_to(ROOT)}: brace depth {depth}")


# Basic syntax balance across script and asset sources.
checked_paths = [p for p in MOD.rglob("*") if p.is_file() and p.suffix.lower() in {".txt", ".asset", ".gfx", ".mod"}]
for path in checked_paths:
    brace_check(path)
check("script and asset files have balanced braces and quoted strings", not errors)

# Parser self-test for escaped characters, braces and comment markers inside strings.
probe = r'''probe = {
    text = "literal } # and escaped quote: \" plus escaped slash: \\"
    nested = { value = yes }
    # ignored closing brace: }
}'''
try:
    check("parser handles escaped quotes/backslashes and quoted braces/comments", "nested = { value = yes }" in extract_block(probe, "probe = {"))
except ValueError:
    check("parser handles escaped quotes/backslashes and quoted braces/comments", False)

raid = read(MOD / "common/raids/lan_nuclear_arsenal_raids.txt")
decisions = read(MOD / "common/decisions/lan_nuclear_arsenal_decisions.txt")
effects = read(MOD / "common/scripted_effects/lan_nuclear_arsenal_effects.txt")
localisation_text = "\n".join(read(p) for p in (MOD / "localisation").rglob("*.yml"))
localisation_keys = set(re.findall(r'(?m)^\s*([A-Za-z0-9_.-]+):\d+\s+"', localisation_text))

# Four raid profiles and their outcome references.
tiers = {
    "lan_pure_fission_raid": (200, 20, "0.12", "lan_arsenal_sfx_pure_fission"),
    "lan_thermonuclear_raid": (350, 35, "0.10", "lan_arsenal_sfx_thermonuclear"),
    "lan_tsar_bomba_raid": (750, 60, "0.08", "lan_arsenal_sfx_tsar_bomba"),
    "lan_antimatter_raid": (1500, 100, "0.05", "lan_arsenal_sfx_antimatter"),
}
check("exactly four unique custom raid definitions exist", len(line_blocks(raid, "lan_pure_fission_raid")) == 1 and all(f"{raid_id} = {{" in raid for raid_id in tiers))
check("unsupported unit_model and rejected prep_time fields are absent", "unit_model = { type = equipment }" not in raid and "prep_time" not in raid)
check("obsolete nested scoped_sound_effect calls are absent", "scoped_sound_effect" not in raid)
for raid_id, (pp, bombers, critical, sfx) in tiers.items():
    try:
        rb = extract_block(raid, f"{raid_id} = {{")
        factors = extract_block(rb, "success_factors = {")
        outcomes = extract_block(rb, "success_levels = {")
        check(f"{raid_id}: 20 command power and 20 preparation days", re.search(r"\bcommand_power\s*=\s*20\b", rb) is not None and re.search(r"\bdays_to_prepare\s*=\s*20\b", rb) is not None)
        check(f"{raid_id}: 1.0 base success and 0.0 base disaster", re.search(r"success\s*=\s*\{\s*base\s*=\s*1\.0\s*\}", factors) is not None and re.search(r"disaster\s*=\s*\{\s*base\s*=\s*0\.0\s*\}", factors) is not None)
        check(f"{raid_id}: conditional critical factor {critical}", re.search(rf"critical\s*=\s*\{{\s*base\s*=\s*{re.escape(critical)}\s*\}}", factors) is not None)
        check(f"{raid_id}: bomber minimum {bombers} and one ordinary nuclear bomb", re.search(rf"amount\s*=\s*\{{\s*min\s*=\s*{bombers}\s*\}}", rb) is not None and "essential_equipment = { nukes = 1 }" in rb and "nuke_type = nuclear_bomb" in rb)
        for outcome_name in ("limited_success", "success", "critical_success"):
            ob = extract_block(outcomes, f"{outcome_name} = {{")
            launch = extract_block(ob, "launch_nuke = {")
            visual = extract_block(ob, "visual_effect = {")
            check(f"{raid_id}/{outcome_name}: native launch parameters retained", field(launch, "province") == "var:ROOT.target_province" and field(launch, "use_nuke") == "no" and field(launch, "nuke_type") == "nuclear_bomb")
            check(f"{raid_id}/{outcome_name}: custom visual entity resolves", field(visual, "entity") == raid_id.replace("_raid", "_nuke_entity") and field(visual, "animation") == "attack")
    except ValueError as exc:
        check(f"{raid_id}: nested raid blocks are balanced ({exc})", False)

# Visual scale chain: root entity + both attached particle registrations share one tier multiplier.
visual_entity_text = read(MOD / "gfx/entities/zz_lan_nuclear_blast_entities.asset")
visual_particle_text = read(MOD / "gfx/entities/zz_lan_arsenal_particles.gfx")
visual_entities = {field(b, "name"): b for b in line_blocks(visual_entity_text, "entity")}
visual_particles = {field(b, "name"): b for b in line_blocks(visual_particle_text, "pdxparticle")}
visual_profiles = {
    "pure_fission": ("1.00", "nuke_file", "nuke_top_file", "nuke_mesh"),
    "thermonuclear": ("3.00", "nuke_big_file", "nuke_big_top_file", "nuke_big_mesh"),
    "tsar_bomba": ("8.00", "nuke_big_file", "nuke_big_top_file", "nuke_big_mesh"),
    "antimatter": ("12.00", "nuke_big_file", "nuke_big_top_file", "nuke_big_mesh"),
}
for tier, (scale, main_type, top_type, mesh) in visual_profiles.items():
    entity_name = f"lan_{tier}_nuke_entity"
    main_name = f"lan_{tier}_nuke_particle"
    top_name = f"lan_{tier}_nuke_top_particle"
    entity_block = visual_entities.get(entity_name, "")
    main_block = visual_particles.get(main_name, "")
    top_block = visual_particles.get(top_name, "")
    check(f"{tier}: root entity uses {scale} scale and expected mesh", field(entity_block, "scale") == scale and field(entity_block, "pdxmesh") == mesh)
    check(f"{tier}: main blast particle uses {scale} scale and expected source", field(main_block, "scale") == scale and field(main_block, "type") == main_type)
    check(f"{tier}: upper cloud particle uses {scale} scale and expected source", field(top_block, "scale") == scale and field(top_block, "type") == top_type)
    expected_tier_sound = tiers[f"lan_{tier}_raid"][3]
    actual_entity_sounds = re.findall(r'soundeffect\s*=\s*"([^"]+)"', entity_block)
    check(f"{tier}: tier detonation sound remains attached to its entity", expected_tier_sound in actual_entity_sounds)

# Tier-specific initial flash lights: radius and falloff scale with the visual tier.
visual_light_text = read(MOD / "gfx/entities/zz_lan_arsenal_nuke_lights.asset")
visual_lights = {field(b, "name"): b for b in line_blocks(visual_light_text, "light")}
visual_light_profiles = {
    "thermonuclear": ("270", "240"),
    "tsar_bomba": ("720", "640"),
    "antimatter": ("1080", "960"),
}
for tier, (radius, falloff) in visual_light_profiles.items():
    light_name = f"lan_{tier}_nuke_big_light"
    light_block = visual_lights.get(light_name, "")
    entity_block = visual_entities.get(f"lan_{tier}_nuke_entity", "")
    check(f"{tier}: initial flash uses its L.A.S. light", re.search(rf"\blight\s*=\s*{re.escape(light_name)}\b", entity_block) is not None)
    check(f"{tier}: initial flash light radius/falloff is {radius}/{falloff}", field(light_block, "radius") == radius and field(light_block, "falloff") == falloff)
check("Pure Fission retains vanilla standard nuclear light", re.search(r"\blight\s*=\s*nuke_light\b", visual_entities["lan_pure_fission_nuke_entity"]) is not None)

# PP costs and decision identifiers.
expected_costs = {"lan_pure_fission_decision": 200, "lan_thermonuclear_decision": 350, "lan_tsar_bomba_decision": 750, "lan_antimatter_decision": 1500}
for decision_id, cost in expected_costs.items():
    match = re.search(rf"{re.escape(decision_id)}\s*=\s*\{{.*?\bcost\s*=\s*(\d+)", decisions, re.S)
    check(f"{decision_id}: authorisation cost {cost} PP", bool(match and int(match.group(1)) == cost))

# Shared/non-shared building handling and synchronized dynamic tokens.
shared_buildings = ("arms_factory", "industrial_complex", "dockyard", "synthetic_refinery", "fuel_silo")
nonshared_buildings = ("infrastructure", "air_base", "anti_air_building", "radar_station", "rocket_site", "nuclear_reactor")
tokens_path = MOD / "common/synchronized_dynamic_tokens/tokens.txt"
tokens = [line.strip() for line in read(tokens_path).splitlines() if line.strip() and not line.lstrip().startswith("#")]
check("synchronized dynamic-token file contains exactly anti_air_building and radar_station", tokens == ["anti_air_building", "radar_station"])
for name in shared_buildings:
    check(f"{name}: shared building uses remove_building", re.search(rf"remove_building\s*=\s*\{{\s*type\s*=\s*{name}\b", effects) is not None)
for name in nonshared_buildings:
    check(f"{name}: non-shared building reads current level and sets computed target", f"building_level@{name}" in effects and re.search(rf"set_building_level\s*=\s*\{{\s*type\s*=\s*{name}\s+level\s*=\s*var:lan_arsenal_target_level", effects) is not None)
    check(f"{name}: non-shared building is not passed to remove_building", re.search(rf"remove_building\s*=\s*\{{\s*type\s*=\s*{name}\b", effects) is None)
check("non-shared reductions include arithmetic and zero-floor checks", "subtract_from_temp_variable = { lan_arsenal_target_level = lan_arsenal_remove_amount }" in effects and effects.count("check_variable = { var = lan_arsenal_target_level value = 0 compare = less_than }") == 6)

# Cross-file sound references: raid outcome -> soundeffect -> sound source -> WAV.
sound_text = read(MOD / "sound/lan_arsenal_blast.asset")
sound_source_blocks = line_blocks(sound_text, "sound")
sfx_blocks = line_blocks(sound_text, "soundeffect")
source_names = {field(b, "name") for b in sound_source_blocks}
sfx_map = {field(b, "name"): b for b in sfx_blocks}
expected_sfx = {item[3] for item in tiers.values()}
check("one L.A.S. source sound and four unique tier soundeffects are defined", len(source_names) == 1 and len(sfx_map) == 4 and expected_sfx.issubset(sfx_map))
category = extract_block(sound_text, "category = {")
check("sound category lists every tier effect", all(name in category for name in expected_sfx))
for name in expected_sfx:
    try:
        sounds = extract_block(sfx_map[name], "sounds = {")
        sound_ref = re.search(r"\bsound\s*=\s*([A-Za-z0-9_]+)", sounds)
        check(f"{name}: references defined source sound", bool(sound_ref and sound_ref.group(1) in source_names))
    except ValueError:
        check(f"{name}: has a sounds block", False)
check("raid outcomes do not use raid-resolution custom_sound hooks", "custom_sound" not in raid)
check("impact WAV exists", (MOD / "sound/lan_arsenal_blast.wav").is_file())
localisation_files = list((MOD / "localisation").rglob("*.yml"))
check("HOI4 localisation YAML files use UTF-8 BOM", bool(localisation_files) and all(path.read_bytes().startswith(b"\\xef\\xbb\\xbf") for path in localisation_files))

# Detonation sound must be on the entity's 0.5-second impact event with the intended spatial profile.
sound_profiles = {
    "pure_fission": ("falloff_nuke", "0.28"),
    "thermonuclear": ("falloff_100", "0.42"),
    "tsar_bomba": ("falloff_100", "0.68"),
    "antimatter": ("falloff_100", "0.90"),
}
for tier, (falloff, volume) in sound_profiles.items():
    sound_name = f"lan_arsenal_sfx_{tier}"
    sound_block = sfx_map.get(sound_name, "")
    entity_block = visual_entities.get(f"lan_{tier}_nuke_entity", "")
    detonation_events = line_blocks(entity_block, "event")
    check(f"{tier}: tier sound plays on the 0.5-second detonation event", any(field(event, "time") == "0.5" and sound_name in event for event in detonation_events))
    check(f"{tier}: sound is 3D with the correct falloff and volume", field(sound_block, "is3d") == "yes" and field(sound_block, "falloff") == falloff and field(sound_block, "volume") == volume)

# Raid target localisation keys and scripted-effect tooltip keys.
for raid_id in tiers:
    try:
        key = field(extract_block(raid, f"{raid_id} = {{"), "target_loc_key")
        check(f"{raid_id}: target localisation key exists", bool(key and key in localisation_keys))
    except ValueError:
        check(f"{raid_id}: target localisation block is parseable", False)
for key in set(re.findall(r"\bcustom_effect_tooltip\s*=\s*([A-Za-z0-9_]+)", effects)):
    check(f"scripted-effect tooltip {key} has localisation", key in localisation_keys)

# WAV file structure and format. Playback is not asserted here.
try:
    wav = (MOD / "sound/lan_arsenal_blast.wav").read_bytes()
    fmt_offset = wav.index(b"fmt ")
    fmt_size = struct.unpack_from("<I", wav, fmt_offset + 4)[0]
    audio_format, channels, sample_rate, _, _, bits = struct.unpack_from("<HHIIHH", wav, fmt_offset + 8)
    check("impact WAV is RIFF/WAVE", wav[:4] == b"RIFF" and wav[8:12] == b"WAVE")
    check("impact WAV is stereo 44.1 kHz 32-bit float", fmt_size >= 16 and audio_format == 3 and channels == 2 and sample_rate == 44100 and bits == 32)
except (OSError, ValueError, struct.error):
    check("impact WAV header and format are readable", False)

if errors:
    print(f"\n{len(errors)} validation error(s).", file=sys.stderr)
    raise SystemExit(1)
print("\nCore source validation passed. This is not a full Clausewitz parser or an in-game presentation test.")
