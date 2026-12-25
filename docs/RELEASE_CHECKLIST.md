# v2.6.0 release checklist

## Source checks

- [x] Both descriptors use version 2.6.0 and matching metadata.
- [x] All four raids use 20 preparation days and 20 command power.
- [x] Base success, base disaster and critical-success factors match the release configuration.
- [x] Authorisation costs, bomber requirements and blast-ring tiers match the release configuration.
- [x] Building-damage effects use the appropriate shared and non-shared building commands.
- [x] All 12 successful raid outcomes retain the documented native \`launch_nuke\` parameters and tier visual references.
- [x] Each tier has matching root-entity, main-particle and upper-particle scale values in source.
- [x] Pure Fission uses the standard nuclear sources; the three higher tiers use the vanilla large-nuke sources.
- [x] Initial big-nuke flash lights have tier-specific radius/falloff values.
- [x] Tier detonation sound events are attached at time 0.5.
- [x] All 12 successful outcomes reference the correct tier-specific, non-positional result-menu sound.
- [x] The four on-map effects use 3D/falloff/volume profiles; the four menu effects use non-3D playback and matching tier volumes.
- [x] Both audio paths use the included original WAV file.
- [x] Localisation YAML is UTF-8 with BOM and the referenced keys are present.

## Package checks

- [x] The ZIP contains the mod folder and matching external descriptor side by side.
- [x] Required assets are included.
- [x] Descriptor metadata and package paths agree.
- [x] Duplicate archive entries and ZIP CRC errors are rejected.
- [x] Release tag and descriptor version must match.

## Checks that require the game

- [ ] Confirm the custom 2D WAV plays when each successful raid-result menu opens.
- [ ] Confirm whether the generic cheer sound still plays alongside the custom menu sound.
- [ ] Confirm the custom 3D impact sound plays at detonation and check overlap with native audio.
- [ ] Compare the initial-frame particle size separately from the later explosion; current testing shows only the first frame is visibly enlarged.
- [ ] Isolate the custom visual entity from the built-in \`launch_nuke\` effect to identify why the later explosion returns to its vanilla appearance.
- [ ] Compare initial light footprints at the same map zoom.
- [ ] Check clipping, culling and performance at each tier.
- [ ] Check building and unit effects in affected states.
- [ ] Check raid outcomes under each global raid-risk setting.
- [ ] Check compatibility with other nuclear mods.

Static checks do not replace these in-game checks.
