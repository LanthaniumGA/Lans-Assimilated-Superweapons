# v2.6.0 source summary

The repository contains the Lan's Arsenal mod source, descriptors, localisation, graphical and sound assets, build scripts, validation scripts and release documentation.

## Current gameplay configuration

- Four raids: Pure Fission, Thermonuclear, Tsar Bomba and Antimatter.
- Authorisation costs: 200, 350, 750 and 1,500 PP.
- Strategic-bomber minimums: 20, 35, 60 and 100.
- Preparation: 20 days for each raid.
- Command power: 20 for each raid.
- Base success factor: 1.0 for each raid.
- Base disaster factor: 0.0 for each raid.
- Critical-success factors: 0.12, 0.10, 0.08 and 0.05.
- Blast-ring tiers: one, two, three and four.
- Each raid requires one ordinary nuclear bomb.

## Current visual/audio configuration

- Pure Fission uses the standard vanilla nuclear entity and particle sources at 1.00.
- Thermonuclear, Tsar Bomba and Antimatter use the vanilla large-nuke mesh and particle sources with configured scale values of 3.00, 8.00 and 12.00.
- Each tier applies the configured multiplier to the root entity and both attached particle registrations.
- The three higher tiers use L.A.S.-specific initial flash lights with matching configured radius/falloff progression.
- In-game testing has shown that particle scale enlarges the initial frame / burst, while the rest of the explosion returns to approximately its normal vanilla size. Sustained explosion-size scaling is not confirmed.
- Tier-specific 3D impact sounds play on the custom entity's detonation event.
- The same original WAV also plays as a 2D result-menu sound for limited-success, success and critical-success outcomes.
- The big-nuke initial flash sound remains vanilla; the 3D impact sounds use tier-specific volume and distance profiles.

The base game supplies the fallout modifiers used by the raid effects. The mod keeps its own raid, particle and light identifiers.

## Validation

\`tools/validate.py\` checks raid values, all twelve result-menu sound references, visual scale references, light references, detonation-event sound references, localisation and scripted-effect consistency. \`tools/validate_release.py\` checks the release configuration, package metadata, vanilla visual-source references, the four 3D and four 2D sound-effect definitions, and WAV format. \`tools/package.py\` builds the installable ZIP and checks its contents.

These scripts check source files and package structure. They do not run the game or verify final audible playback, sustained rendered dimensions or performance.
