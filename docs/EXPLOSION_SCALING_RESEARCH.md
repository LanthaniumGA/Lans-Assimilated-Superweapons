# Nuclear visual effects

## Vanilla visual sets

Hearts of Iron IV 1.20.2.1 includes standard and large-nuke visual sets.

- The standard entity uses `nuke_mesh`, entity scale `0.5`, and the `nuke_file` / `nuke_top_file` particle sources.
- The large-nuke entity uses `nuke_big_mesh`, entity scale `0.7`, and the `nuke_big_file` / `nuke_big_top_file` particle sources.

The large particle sources use a wider shockwave and larger plume structures than the standard sources. Both sets are registered by the game's particle definitions.

## v2.6.0 visual setup

The mod registers a separate main-cloud and upper-cloud particle handle for each raid. Pure Fission uses the standard particle pair. Thermonuclear, Tsar Bomba and Antimatter use the large-nuke pair.

| Raid | Main and upper particle sources | Registration scale | Entity mesh | Entity scale |
|---|---|---:|---|---:|
| Pure Fission | `nuke_file` / `nuke_top_file` | 2.00 | `nuke_mesh` | 0.5 |
| Thermonuclear | `nuke_big_file` / `nuke_big_top_file` | 4.00 | `nuke_big_mesh` | 0.7 |
| Tsar Bomba | `nuke_big_file` / `nuke_big_top_file` | 8.00 | `nuke_big_mesh` | 0.7 |
| Antimatter | `nuke_big_file` / `nuke_big_top_file` | 12.00 | `nuke_big_mesh` | 0.7 |

The scale values apply to the particle registrations. Entity scale is a separate setting.

## Validation

The source checks confirm that the particle handles, entity meshes and event references are present and linked to the expected vanilla assets. They do not measure the final on-screen size, clipping, culling or performance. Those details depend on the game renderer and should be checked in-game at a fixed map zoom.
