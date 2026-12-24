# Mod structure

## Raid flow

1. Authorisation decisions add the required idea flags.
2. Four raid definitions register in the game's nuclear raid category.
3. Each raid checks its strategic-bomber minimum and requires one ordinary nuclear bomb.
4. All four raids use 20 days of preparation and 20 command power.
5. The scripted base success factor is 1.0 and the base disaster factor is 0.0. Critical-success factors differ by raid.
6. Each successful outcome calls `launch_nuke` with `use_nuke = no` and `nuke_type = nuclear_bomb`.
7. Scripted effects apply the additional blast rings to neighbouring states.
8. Successful outcomes call the raid's `custom_sound` entry and spawn the tier-specific visual entity.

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

- The mod uses unique `lan_*` identifiers and does not replace vanilla nuclear raid definitions.
- The nested `nuke_type` parameter in `launch_nuke` is used by vanilla nuclear raid definitions.
- The base game defines `fallout_atomic` and `fallout_thermonuclear` in `common/dynamic_modifiers/wuw_dynamic_modifiers.txt` in HOI4 1.20.2.1.
- Pure Fission uses the standard nuclear particle and entity assets. The three higher tiers use the large-nuke particle sources and entity structure.
- Shared factory and refinery buildings use `remove_building`. Other supported buildings are reduced from their current level and clamped at zero before `set_building_level` is called.
- The raid outcome also requests a visual entity after `launch_nuke`. The interaction between those two visual paths should be checked in the game.
