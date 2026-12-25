# v2.6.0 release checklist

## Source checks

- [x] Both descriptors use version 2.6.0 and matching metadata.
- [x] All four raids use 20 preparation days and 20 command power.
- [x] Base success, base disaster and critical-success factors match the release configuration.
- [x] Authorisation costs, bomber requirements and blast-ring tiers match the release configuration.
- [x] Building-damage effects use the appropriate shared and non-shared building commands.
- [x] All 12 raid outcomes retain the documented native `launch_nuke` parameters and tier visual references.
- [x] Each tier has matching root-entity, main-particle and upper-particle scale values.
- [x] Pure Fission uses the standard nuclear sources; the three higher tiers use the vanilla large-nuke sources.
- [x] Initial big-nuke flash lights have tier-specific radius/falloff values.
- [x] Tier detonation sound events are attached at time 0.5, not to raid-result `custom_sound` hooks.
- [x] Sound effects use the expected 3D/falloff/volume profiles and the included WAV file.
- [x] Localisation YAML is UTF-8 with BOM and the referenced keys are present.

## Package checks

- [x] The ZIP contains the mod folder and matching external descriptor side by side.
- [x] Required assets are included.
- [x] Descriptor metadata and package paths agree.
- [x] Duplicate archive entries and ZIP CRC errors are rejected.
- [x] Release tag and descriptor version must match.

## Checks that require the game

- [ ] Confirm the custom tier sound plays at the detonation event rather than at the raid-result menu.
- [ ] Check whether the built-in `launch_nuke` path adds overlapping native sound or visuals.
- [ ] Compare all four explosion sizes and initial light footprints at the same map zoom.
- [ ] Check that the main blast and upper cloud preserve their proportions.
- [ ] Check clipping, culling and performance at each tier.
- [ ] Check building and unit effects in affected states.
- [ ] Check raid outcomes under each global raid-risk setting.
- [ ] Check compatibility with other nuclear mods.

Static checks do not replace these in-game checks.
