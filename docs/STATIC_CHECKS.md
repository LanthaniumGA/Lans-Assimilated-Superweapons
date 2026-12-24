# Static source checks

The validation scripts check the following parts of the source tree.

## Raid definitions

- Four unique raid definitions and their authorisation decisions.
- Preparation time, command power, base success, base disaster and critical-success factors.
- Strategic-bomber minimums and nuclear-bomb requirements.
- Native `launch_nuke` parameters, outcome sound references and visual-entity references.

## Scripted effects

- Shared buildings use `remove_building`.
- Non-shared buildings are reduced from their current level, clamped at zero and updated with `set_building_level`.
- The synchronized dynamic-token file contains the anti-air and radar building tokens.

## Audio and visual assets

- Each raid outcome refers to the matching sound effect.
- Sound effects refer to the declared source sound and included WAV file.
- WAV format is checked as RIFF/WAVE, stereo, 44.1 kHz and 32-bit IEEE float.
- Particle registrations and entity references are checked for all four tiers.
- The standard and large-nuke particle sources are checked against optional local vanilla reference archives when those archives are available.

## Package

- Descriptor metadata and version-derived paths agree.
- Required files are present in the package.
- Duplicate ZIP entries and CRC errors are rejected.
- The release tag must match the descriptor version.

These checks are not a full Clausewitz parser and do not execute the game. They cannot confirm sound playback, rendered explosion size, performance or compatibility with every combination of mods.
