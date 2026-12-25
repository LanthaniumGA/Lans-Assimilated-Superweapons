# Nuclear visual scaling

## Vanilla visual sets

Hearts of Iron IV 1.20.2.1 provides two nuclear visual sets:

- The standard entity uses `nuke_mesh`, with the `nuke_file` / `nuke_top_file` particle sources.
- The large-nuke entity uses `nuke_big_mesh`, with the `nuke_big_file` / `nuke_big_top_file` particle sources.

Pure Fission uses the standard pair. Thermonuclear, Tsar Bomba and Antimatter use the large-nuke pair.

## L.A.S. scale progression

The intended relative size progression is 1× / 3× / 8× / 12×, with 1.00 as the normal baseline. The same tier multiplier is applied to all three scale-bearing controls in each custom visual: the root entity, its main-blast particle registration, and its upper-cloud particle registration.

| Weapon | Main / upper particle sources | Root entity mesh | Root entity scale | Main particle scale | Upper particle scale |
|---|---|---|---:|---:|---:|
| Pure Fission | `nuke_file` / `nuke_top_file` | `nuke_mesh` | 1.00× | 1.00× | 1.00× |
| Thermonuclear | `nuke_big_file` / `nuke_big_top_file` | `nuke_big_mesh` | 3.00× | 3.00× | 3.00× |
| Tsar Bomba | `nuke_big_file` / `nuke_big_top_file` | `nuke_big_mesh` | 8.00× | 8.00× | 8.00× |
| Antimatter | `nuke_big_file` / `nuke_big_top_file` | `nuke_big_mesh` | 12.00× | 12.00× | 12.00× |

The core and upper-cloud registrations deliberately receive identical multipliers. This keeps their relative proportions unchanged rather than producing four differently shaped explosions. The particle source definitions themselves are not edited.

## Separate illumination effects

The entity events also reference vanilla light definitions, including `nuke_big_light` and `nuke_flash`. Light radius is configured separately from entity and particle scales and controls illumination, not the size of the blast particles. Those light definitions remain unchanged in this scaling pass; they are not counted as explosion-size controls.

## Validation limits

Static checks verify that the root entity and both attached particle registrations use the specified tier multiplier and that each tier still references the intended vanilla particle sources and mesh. They cannot prove the final rendered size or that the engine composes entity and particle scale multiplicatively, additively, or by another rule. The 1× / 3× / 8× / 12× values are therefore the configured scale progression; rendered size, clipping, culling and performance still require an in-game comparison at the same map zoom.
