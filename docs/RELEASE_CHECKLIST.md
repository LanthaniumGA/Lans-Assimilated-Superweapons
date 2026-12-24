# v2.6.0 release checklist

## Source checks

- [x] Both descriptors use version 2.6.0 and matching metadata.
- [x] All four raids use 20 preparation days and 20 command power.
- [x] Base success, base disaster and critical-success factors match the release configuration.
- [x] Authorisation costs, bomber requirements and blast-ring tiers match the release configuration.
- [x] Building-damage effects use the appropriate shared and non-shared building commands.
- [x] Audio references resolve to the four sound effects and the included WAV file.
- [x] Visual entities refer to the intended particle registrations and vanilla particle sources.
- [x] Localisation keys used by the raids and scripted effects are present.

## Package checks

- [x] The ZIP contains the mod folder and matching external descriptor side by side.
- [x] Required assets are included.
- [x] Descriptor metadata and package paths agree.
- [x] Duplicate archive entries and ZIP CRC errors are rejected.
- [x] Release tag and descriptor version must match.

## Checks that require the game

- [ ] Confirm that the custom impact sound plays.
- [ ] Compare the four explosion sizes at the same map zoom.
- [ ] Check clipping, culling and performance.
- [ ] Check building and unit effects in affected states.
- [ ] Check raid outcomes under each global raid-risk setting.
- [ ] Check compatibility with other nuclear mods.

Static checks do not replace these in-game checks.
