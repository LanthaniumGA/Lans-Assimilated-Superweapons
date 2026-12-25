# Nuclear visual scaling

## Vanilla visual sets

Hearts of Iron IV 1.20.2.1 provides two nuclear visual sets:

- The standard entity uses `nuke_mesh`, with the `nuke_file` / `nuke_top_file` particle sources.
- The large-nuke entity uses `nuke_big_mesh`, with the `nuke_big_file` / `nuke_big_top_file` particle sources.

Pure Fission uses the standard pair. Thermonuclear, Tsar Bomba and Antimatter use the large-nuke pair. The existing vanilla big-nuke particle structures are retained; L.A.S. does not create new particle shapes or alter their subsystem geometry.

## L.A.S. scale progression

The configured size progression is 1× / 3× / 8× / 12×, with 1.00 as the normal baseline. The same tier multiplier is applied to the root entity, its main-blast particle registration and its upper-cloud particle registration.

| Weapon | Main / upper particle sources | Root mesh | Entity scale | Main scale | Upper scale |
|---|---|---|---:|---:|---:|
| Pure Fission | `nuke_file` / `nuke_top_file` | `nuke_mesh` | 1.00 | 1.00 | 1.00 |
| Thermonuclear | `nuke_big_file` / `nuke_big_top_file` | `nuke_big_mesh` | 3.00 | 3.00 | 3.00 |
| Tsar Bomba | `nuke_big_file` / `nuke_big_top_file` | `nuke_big_mesh` | 8.00 | 8.00 | 8.00 |
| Antimatter | `nuke_big_file` / `nuke_big_top_file` | `nuke_big_mesh` | 12.00 | 12.00 | 12.00 |

The main blast and upper cloud receive identical multipliers, so the configuration does not intentionally change their relative proportions.

## Lights and initial flash

The standard Pure Fission entity retains vanilla `nuke_light` (radius 50, falloff 40). Each large-nuke entity uses its own L.A.S. copy of vanilla `nuke_big_light` for the initial flash. The red colour, intensity, position and fade animation are retained, while radius and falloff follow the weapon multiplier:

| Weapon | Initial flash light | Radius | Falloff |
|---|---|---:|---:|
| Pure Fission | `nuke_light` | 50 | 40 |
| Thermonuclear | `lan_thermonuclear_nuke_big_light` | 270 | 240 |
| Tsar Bomba | `lan_tsar_bomba_nuke_big_light` | 720 | 640 |
| Antimatter | `lan_antimatter_nuke_big_light` | 1,080 | 960 |

The later `nuke_flash` light event from the vanilla big-nuke entity remains unchanged. Its definition was not found in the available extracted text, so L.A.S. does not invent a replacement for it.

Light radius and falloff affect illumination, not particle or mesh dimensions. They are scaled as part of the overall visual presentation but are not counted as a substitute for blast scaling.

## Detonation audio

The four tier-specific sound effects are attached directly to the custom entity detonation events at time 0.5. They use the included WAV source, 3D playback, and tier volumes 0.28 / 0.42 / 0.68 / 0.90. Pure Fission uses `falloff_nuke`; the three large-nuke tiers use `falloff_100`. The large-nuke flash sound at time zero remains the vanilla `nuke_big_light_flash` event. No raid-result `custom_sound` hooks remain.

The built-in `launch_nuke` path may also emit native nuclear visuals or audio. Its engine implementation is not present in the extracted reference, so possible overlap must be checked in-game.

## Validation limits

Static checks verify the root entity, both particle registrations, initial flash lights, event references, sound effects and sound source. They cannot prove the exact final rendered size or that the engine combines entity and particle scales multiplicatively, additively or by another rule. The table represents the configured progression. Rendered size, illumination, clipping, culling, audible distance and performance still require an in-game comparison at the same map zoom.
