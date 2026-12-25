# Static source checks

The validation scripts check the following parts of the source tree.

## Raid definitions

- Four unique raid definitions and their authorisation decisions.
- Preparation time, command power, base success, base disaster and critical-success factors.
- Strategic-bomber minimums and nuclear-bomb requirements.
- Native \`launch_nuke\` parameters and tier-specific visual-entity references.
- All twelve successful-outcome \`custom_sound\` references resolve to the correct tier-specific result-menu effects.

## Scripted effects

- Shared buildings use \`remove_building\`.
- Non-shared buildings are reduced from their current level, clamped at zero and updated with \`set_building_level\`.
- The synchronized dynamic-token file contains the anti-air and radar building tokens.

## Audio and visual assets

- Root entity, main-blast particle and upper-cloud particle scale values match the configured 1× / 3× / 8× / 12× progression.
- Each tier points to the expected vanilla standard or large-nuke particle sources and mesh.
- The three higher tiers point to L.A.S.-specific initial flash lights with the expected radius/falloff values.
- Entity events reference the correct tier detonation sound at the blast event.
- Four 3D detonation sound effects and four non-positional result-menu sound effects reference the declared WAV source.
- The on-map effects retain their intended tier falloff and volume profiles; the result-menu effects retain their matching tier volumes without 3D falloff.
- WAV format is checked as RIFF/WAVE, stereo, 44.1 kHz and 32-bit IEEE float.
- Localisation YAML files are checked for the required UTF-8 BOM.
- The standard and large-nuke particle sources are checked against optional local vanilla reference archives when those archives are available.

## Package

- Descriptor metadata and version-derived paths agree.
- Required files are present in the package.
- Duplicate ZIP entries and CRC errors are rejected.
- The release tag must match the descriptor version.

These checks are not a full Clausewitz parser and do not execute the game. They cannot confirm that the result-menu sound plays in-game, the sustained rendered explosion size, performance or compatibility with every combination of mods.
