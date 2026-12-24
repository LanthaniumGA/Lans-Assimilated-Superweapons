# v2.6.0 source summary

The repository contains the Lan's Arsenal mod source, descriptors, localisation, graphical and sound assets, build scripts and release documentation.

## Current configuration

- Four raids: Pure Fission, Thermonuclear, Tsar Bomba and Antimatter.
- Authorisation costs: 200, 350, 750 and 1,500 PP.
- Strategic-bomber minimums: 20, 35, 60 and 100.
- Preparation: 20 days for each raid.
- Command power: 20 for each raid.
- Base success factor: 1.0 for each raid.
- Base disaster factor: 0.0 for each raid.
- Critical-success factors: 0.12, 0.10, 0.08 and 0.05.
- Blast-ring tiers: one, two, three and four.

The base game supplies the fallout modifiers used by the raid effects. The mod keeps its own raid and particle identifiers.

## Validation

`tools/validate.py` checks the mod's source structure and cross-file references. `tools/validate_release.py` checks the release configuration, package metadata, visual references and WAV format. `tools/package.py` builds the installable ZIP and checks its contents.

These scripts check source files and package structure. They do not run the game or verify the final sound and visual output.
