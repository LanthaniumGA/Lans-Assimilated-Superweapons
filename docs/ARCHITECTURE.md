# Mod structure

## Raid flow

1. Authorisation decisions add the required idea flags.
2. Four raid definitions register in the game's nuclear raid category.
3. Each raid checks its strategic-bomber minimum and requires one ordinary nuclear bomb.
4. All four raids use 20 days of preparation and 20 command power.
5. The scripted base success factor is 1.0 and the base disaster factor is 0.0. Critical-success factors differ by raid.
6. Each successful outcome calls \`launch_nuke\` with \`use_nuke = no\` and \`nuke_type = nuclear_bomb\`.
7. Scripted effects apply the additional blast rings to neighbouring states.
8. Successful outcomes request the tier-specific visual entity. Each entity emits its custom 3D impact sound at the detonation event. The \`limited_success\`, \`success\` and \`critical_success\` outcome blocks also reference a tier-specific 2D result-menu sound through \`custom_sound\`. The three large-nuke tiers use their own scaled initial flash lights while retaining the vanilla flash sound.

The game-wide raid-risk setting can modify final outcome calculations. The scripted base factors do not override those global settings.

## Raid configuration

| Raid | Authorisation cost | Bomber minimum | Preparation | Command power | Base success | Critical factor | Base disaster |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pure Fission | 200 PP | 20 | 20 days | 20 | 1.0 | 0.12 | 0.0 |
| Thermonuclear | 350 PP | 35 | 20 days | 20 | 1.0 | 0.10 | 0.0 |
| Tsar Bomba | 750 PP | 60 | 20 days | 20 | 1.0 | 0.08 | 0.0 |
| Antimatter | 1,500 PP | 100 | 20 days | 20 | 1.0 | 0.05 | 0.0 |

These values are part of the v2.6.0 balance configuration.

## Implementation notes

- The mod uses unique \`lan_*\` identifiers and does not replace vanilla nuclear raid definitions.
- The nested \`nuke_type\` parameter in \`launch_nuke\` is used by vanilla nuclear raid definitions.
- The base game defines \`fallout_atomic\` and \`fallout_thermonuclear\` in \`common/dynamic_modifiers/wuw_dynamic_modifiers.txt\` in HOI4 1.20.2.1.
- Pure Fission uses the standard nuclear entity and particle sources at a 1.00 baseline. The three higher tiers use the big-nuke mesh and particle sources, with the root entity and both attached particle registrations set to 3.00, 8.00 and 12.00. Their initial light radius/falloff values follow the same configured tier progression.
- Runtime observation: the particle multiplier visibly enlarges the initial frame / burst, but the remaining explosion returns to approximately its vanilla size. The cause has not been isolated; do not treat the configured values as confirmed sustained explosion sizes.
- Four 3D detonation sound effects and four non-positional result-menu sound effects share the same original WAV source. The raid-result hooks use \`custom_sound\` only for limited-success, success and critical-success outcomes.
- Shared factory and refinery buildings use \`remove_building\`. Other supported buildings are reduced from their current level and clamped at zero before \`set_building_level\` is called.
- The built-in \`launch_nuke\` rendering/audio interaction remains an engine-level uncertainty; check for overlapping native visuals or sounds in-game.
