# v2.6.0 technical notes

## Version and game target

- Mod version: 2.6.0.
- Supported game version: 1.20.*.
- The source references were compared with Hearts of Iron IV 1.20.2.1.

## Raid configuration

| Raid | Authorisation | Bombers | Preparation | Command power | Base success | Critical factor | Base disaster |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pure Fission | 200 PP | 20 | 20 days | 20 | 1.0 | 0.12 | 0.0 |
| Thermonuclear | 350 PP | 35 | 20 days | 20 | 1.0 | 0.10 | 0.0 |
| Tsar Bomba | 750 PP | 60 | 20 days | 20 | 1.0 | 0.08 | 0.0 |
| Antimatter | 1,500 PP | 100 | 20 days | 20 | 1.0 | 0.05 | 0.0 |

The game-wide raid-risk setting can modify final outcomes. The values above are the base factors defined by the mod.

## Vanilla references

- `fallout_atomic` and `fallout_thermonuclear` are defined in the base game's `common/dynamic_modifiers/wuw_dynamic_modifiers.txt` in version 1.20.2.1.
- Vanilla nuclear raid definitions use `nuke_type` inside `launch_nuke`.
- The large-nuke entity uses `nuke_big_mesh`, `nuke_big_file` and `nuke_big_top_file`.

Reference archives from the game installation are not included in this repository. Local validation can use copies from the installed game.

## Building effects

Shared factories and refineries use `remove_building` with an amount to remove. Other supported buildings are reduced from their current level using temporary arithmetic, a zero floor and `set_building_level`. The synchronized dynamic-token file declares `anti_air_building` and `radar_station`.

## Audio

Each successful outcome refers to its tier-specific sound effect through the raid outcome's `custom_sound` field. The sound effects use the included WAV file. The native nuclear entity sound remains in place.

The validator checks the sound references and WAV format. It does not establish whether the sound is audible during gameplay.

## Visual effects

The mod registers separate main-cloud and upper-cloud particles for each tier. Pure Fission uses the standard nuclear particles; the other three raids use the large-nuke particles and entity structure. Registration scales are 2.00, 4.00, 8.00 and 12.00.

Static checks confirm the source references. The final rendered size, clipping, culling and performance require an in-game check. The raid definition calls both `launch_nuke` and a custom `visual_effect`; their interaction in the renderer is not established by the script files alone.
